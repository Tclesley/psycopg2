import psycopg2

#establishing a new database 
conn=psycopg2.connect(host='localhost',port=5432,user='postgres',password='1234',dbname='myduka')

#creating a cursor object to perform operations
cur=conn.cursor()


def get_profit_per_day():
  cur.execute("""select product_name,sum(stocks.quantity_at_hand*(products.selling_price-products.buying_price)) as profit from sales join products on sales.product_id=products.id group by product_name""")
  
  profit_per_day=cur.fetchall()
  return(profit_per_day)
profit_per_day=get_profit_per_day()
print(profit_per_day)