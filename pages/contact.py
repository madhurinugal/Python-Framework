class contact:
    def __init__(self,page):
        self.page=page

        # Contact Us Form
        self.field1=page.locator('(//a[text()="Contact us"])[1]')
        self.field2=page.locator('(//input[@placeholder="Your Name"])[2]')
        self.field3=page.locator('(//input[@placeholder="Your Mail"])[2]')
        self.field4=page.locator('(//input[@placeholder="Your Company"])[2]')
        self.field5=page.locator('(//select[@name="service"])[2]')
        self.field6=page.locator('(//input[@placeholder="Your Phone"])[2]')
        self.field7=page.locator('(//textarea[@placeholder="Message"])[2]')
                                                                                 
    def contact_fill(self):
        self.field1.click()
        self.page.wait_for_load_state('load')
        self.field2.fill("madhuri")
        self.field3.fill("madhuri.nugal@gmail.com")
        self.field4.type("webware")
        self.field5.select_option("App Development")
        self.field6.fill("9527769373")
        self.field7.type("This is a test message.")

        self.page.wait_for_timeout(5000)
    #  self.page.pause()
    



        
       
