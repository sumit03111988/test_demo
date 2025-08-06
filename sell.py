import  logging
from kiteconnect import  KiteConnect
import mysql.connector
from datetime import datetime

# disconnecting from server

logging.basicConfig(level=logging.DEBUG)

kite=KiteConnect(api_key="c4nfu3ywxvi3sz31")

print(kite.login_url())

#data=kite.generate_session("XbJETYvLJ7Px7KvrSfsAoG77jgFL5aXQ",api_secret="lcnwm99o2auteop403264wnm0k9dbo1b")

#print(data)
access_token="bPTa6R3osdOmkB7oz8HFAVgc1JoN9D7G"
kite.set_access_token(access_token)

class SellMarket:

    def sellOrder(self):
        try:
            order_id = kite.place_order(tradingsymbol="INFY",
                                        exchange=kite.EXCHANGE_NSE,
                                        transaction_type=kite.TRANSACTION_TYPE_SELL,
                                        quantity=1,
                                        variety=kite.VARIETY_AMO,
                                        order_type=kite.ORDER_TYPE_MARKET,
                                        product=kite.PRODUCT_CNC,
                                        validity=kite.VALIDITY_DAY)

            logging.info("Order placed. ID is: {}".format(order_id))
        except Exception as e:
            logging.info("Order placement failed: {}".format(e.message))


    def updateData(self,symbol,sellFlag=1):

        try:

            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                passwd="Neelam5@1988",
                database="market"
            )
            # preparing a cursor object
            cursorObject = conn.cursor()
            cursorObject.execute("""
               UPDATE market.share_details
               SET sellFlag=%s,lastupdate=%s
               WHERE symbol=%s
            """, (sellFlag,datetime.now(),symbol))


            conn.commit()

        except Exception as e:
            print(e)

        finally:
            if (conn is not None) or (conn.is_connected()):
                conn.close()

    def sellProcessing(self):

        try:

                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    passwd="Neelam5@1988",
                    database="market"
                )
                # preparing a cursor object
                cursorObject = conn.cursor()
                cursorObject.execute("""Select * from market.share_details where flag=1 and sellFlag=0""")

                result = cursorObject.fetchall()
                for x in result:
                    ticker=x[1]
                    current_traded_price = kite.ltp(ticker)[ticker]['last_price']
                    buy_price=x[2]
                    findPercentage = self.percent(buy_price, current_traded_price)

                    if(findPercentage>0.5):
                        if(ticker in self.fetchAllOrders()):

                            print("selling execute in profit")
                            self.updateData(ticker,1)

                    elif(findPercentage<-0.5):
                        if(ticker in self.fetchAllOrders()):

                            print("selling execute in Loss")
                            self.updateData(ticker, 1)



        except Exception as e:
            print(e)
            pass

    def percent(self,a,b):

        result=float(((b-a) *100)/a)

        return result

    def fetchAllOrders(self):
        lst_orders=kite.orders()

        return lst_orders


objSell=SellMarket()
objSell.sellProcessing()