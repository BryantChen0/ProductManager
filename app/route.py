from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user, login_required
from app.extensions import db
from app.models import User, Product
from app.forms import login_form, register_form, product_form
from urllib.parse import urlparse

#blueprint class use for design how each request page logic.
def main_routes():
    bp = Blueprint('main', __name__)

    @bp.route('/')
    def index():
        return render_template('base.html')

    @bp.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('main.index'))
        form = login_form()
        if form.validate_on_submit():
            user = User.query.filter_by(username=form.username.data).first()
            if user is None or not user.check_password(form.password.data):
                flash('invalid username or password')
                return redirect(url_for('main.login'))
            login_user(user, remember=form.remember_me.data)
            next_page = request.args.get('next')
            if not next_page or urlparse(next_page).netloc != '':
                next_page = url_for('main.index')
            return redirect(next_page)
        return render_template('login.html', title='Login', form=form)

    @bp.route('/logout')
    def logout():
        logout_user()
        return redirect(url_for('main.index'))

    @bp.route('/register', methods=['GET', 'POST'])
    def register():
        if current_user.is_authenticated:
            return redirect(url_for('main.index'))
        form = register_form()
        if form.validate_on_submit():
            user = User()
            user.username = form.username.data
            user.email = form.email.data
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            flash('register successful!')
            return redirect(url_for('main.login'))
        return render_template('register.html', title='Register', form=form)

    @bp.route('/products')
    @login_required
    def products():
        products = Product.query.all()
        return render_template('products.html', title='Manage Product', products=products)

    @bp.route('/add_products', methods=['GET', 'POST'])
    @login_required
    def add_products():
        form = product_form()
        if form.validate_on_submit():
            product = Product(
                productname=form.productname.data,
                price=form.price.data,
                description=form.description.data,
                stock=form.stock.data,
                user_id=current_user.id
            )
            db.session.add(product)
            db.session.commit()
            return redirect(url_for('main.products'))
        return render_template('add_product.html', title='Add Product', form=form)

    @bp.route('/edit_product/<int:id>', methods=['GET', 'POST'])
    @login_required
    def edit_product(id):
        product = Product.query.get_or_404(id)
        if product.user_id != current_user.id:
            flash("you can't edit it")
            return redirect(url_for('main.products'))

        form = product_form(obj=product)
        if form.validate_on_submit():
            product.productname = form.productname.data
            product.price = form.price.data
            product.description = form.description.data
            product.stock = form.stock.data
            db.session.commit()
            flash('Renew success!')
            return redirect(url_for('main.products'))
        return render_template('edit_product.html', title='Edit Product', form=form, product=product)

    @bp.route('/delete_product/<int:id>')
    @login_required
    def delete_product(id):
        product = Product.query.get_or_404(id)
        if product.user_id != current_user.id:
            flash("you can't delete it")
            return redirect(url_for('main.products'))

        db.session.delete(product)
        db.session.commit()
        flash('Product deleted')
        return redirect(url_for('main.products'))

    return bp
