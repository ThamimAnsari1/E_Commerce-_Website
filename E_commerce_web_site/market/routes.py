from market import app, db
from flask import render_template, redirect, url_for, flash, request
from market.model import Items, User
from market.form import RegisterForm, LoginForm, PurchaseForm, SellForm
from flask_login import login_user, current_user,logout_user,login_required

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/dashboard',methods=["GET","POST"])
@login_required
def dashboard():
    purchase_form=PurchaseForm()
    sellform=SellForm()
    if request.method=='POST':
        purchased_item= request.form.get("purchase_item")
        p_item_obj=Items.query.filter_by(name=purchased_item).first()
        if p_item_obj:
            if current_user.can_buy(p_item_obj):
                p_item_obj.owner = current_user.id
                current_user.budget-=p_item_obj.price
                db.session.commit()

                flash( f"YOu have succcessfully {p_item_obj.name} for {p_item_obj.price} " , category='success' )
                return redirect(url_for('dashboard'))
            else:
                flash(f"Sorry you have insufficient funds to buy",category='danger' )

        sell_item= request.form.get("sell_item")
        s_item_obj=Items.query.filter_by(name=sell_item).first()
        if s_item_obj:
            if current_user.can_sell(s_item_obj):
                s_item_obj.sell(current_user)
        return redirect(url_for('dashboard'))
                
                
                
    
    ownd_item = Items.query.filter_by(owner=current_user.id)

    return render_template("Dashbord.html", items=Items.query.filter_by(owner=None), purchase_form=purchase_form , ownd_item=ownd_item , sellform=sellform)

@app.route('/add_items', methods=["GET", "POST"])
def additems():
    if request.method == "POST":
        name = request.form["name"]
        price = request.form["price"]
        barcode = request.form["barcode"]
        description = request.form["description"]

        if current_user.is_authenticated:
            owner_id = current_user.id
        else:
            owner_id = None

        new_item = Items(name=name, price=price, barcode=barcode, description=description, owner=owner_id)
        db.session.add(new_item)
        db.session.commit()

    return render_template("add.html")

@app.route('/register', methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        new_user = User(
            name=form.name.data,
            password=form.Password1.data,
            email_address=form.email.data
        )
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        return redirect(url_for('home'))

    if form.errors != {}:
        for err_msg in form.errors.values():
            flash(f"Error creating user: {err_msg}", category="danger")

    return render_template("rgister.html", form=form)

@app.route('/login', methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        attempted_user = User.query.filter_by(name=form.name.data).first()
        if attempted_user and attempted_user.verify_password(form.Password.data):
            login_user(attempted_user)
            flash(f"Welcome {attempted_user.name}, you have successfully logged in!", category='success')
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid user credentials", category='danger')

    return render_template("login.html", form=form)


@app.route('/logout')
def logout():
    logout_user()
    flash("You have been logged out successfull", category="info")

    return redirect(url_for('home'))
