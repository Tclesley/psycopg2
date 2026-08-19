import psycopg2

#establishing a new database 
conn=psycopg2.connect(host='localhost',port=5432,user='postgres',password='1234',dbname='myduka')

#creating a cursor object to perform operations
cur=conn.cursor()

def get_products():
  cur.execute('select * from products')
  products=cur.fetchall()
  return products


def insert_products(name,buying_price,selling_price):
  cur.execute("insert into products(name,buying_price,selling_price) VALUES (%s,%s,%s)",(name,buying_price,selling_price))
  conn.commit()
 
product1=('hp probook',35000,42000)
product2=('shoes',2300,4500)
  
insert_products(*product1)
insert_products(*product2)
  
products=get_products()
print(products)

def get_sales():
  cur.execute("select * from sales")
  sales=cur.fetchall()
  return sales

def insert_sales(sales_values):
  cur.execute("insert into sales(product_id,quantity) values(%s,%s)",sales_values)
  conn.commit()
  
sale001=(4,40)
sale002=(5,28)

insert_sales(sale001)
insert_sales(sale002)

sales=get_sales()
print(sales)


def get_stock():
  cur.execute("select*from stock")
  stock=cur.fetchall()
  return stock

def insert_stock(stock_values):
  cur.execute("insert into stock(product_id,quantity_on_hand) values (%s,%s)",stock_values)
  conn.commit
  
stock1=(1,100)
stock2=(2,50)
  
insert_stock(stock1)
insert_stock(stock1)
   
stock_data=get_stock()
print(stock_data)

def get_sales_per_products():
  cur.execute("""select products.name , sum(sales.quantity * products.selling_price ) as total_sales from sales join products on 
sales.product_id = products.id group by products.name""")

  sales_per_products=cur.fetchall()
  return sales_per_products

sales_per_products=get_sales_per_products()
print(sales_per_products)

def get_profit_per_day():
  cur.execute(""" select date(sales.created_at) as day, sum((products.selling_price - products.buying_price) * sales.quantity) as total_profit from sales join products on sales.product_id = products.id group by day """)
  profit_per_day=cur.fetchall()
  return(profit_per_day)
profit_per_day=get_profit_per_day()
print(profit_per_day)

def get_sales_per_day():
  cur.execute("""select date(sales.created_at) as day_sales,sum(quantity*selling_price) from sales join products on sales.product_id=products.id group by date(sales.created_at)""")
  
  sales_per_day=cur.fetchall()
  return(sales_per_day)
sales_per_day=get_sales_per_day()
print(sales_per_day)