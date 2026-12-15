class verticals:
    def __init__(self,page):
        self.page=page

        self.verticals = page.locator('(//a[text()="Verticals"])[1]')
        
        # Verticals - Trading Menu
        self.trading = page.locator('//strong[text()="Trading"]')
        self.T1=page.locator('(//a[text()="Stock Trading"])[1]')
        self.T2=page.locator('//a[text()="Algo Trading"]')
        self.T3=page.locator('//a[text()="Paper Trading"]')
        self.T4=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.T5=page.locator('(//a[text()="CFD Trading"])[1]')
        self.T6=page.locator('(//a[text()="Web Portal Trading"])[1]')
        self.T7=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
        self.trading_options=[self.trading, self.T1,self.T2,self.T3,self.T4,self.T5,self.T6,self.T7]

        # Verticals - Retail and Ecommerce 
        self.recom=page.locator('//strong[text()="Retail and Ecommerce"]')
        self.re1=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[1]') #not working
        self.re2=page.locator('//a[text()="eCommerce App Development"]')
        self.re = [self.re1,self.re2]

        # Verticals - Healthcare 
        self.healthcare = page.locator('//strong[text()="Healthcare"]')
        self.h1= page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.h2 = page.locator('(//a[text()="Health tracking App"])[1]')
        self.h = [self.h1,self.h2]

        # Verticals - Fintech 
        self.fintech = page.locator('//strong[text()="Fintech"]')
        self.f1=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.f2=page.locator('(//a[text()="Crypto"])[1]')
        self.f = [self.f1,self.f2]

        # Verticals - customapp 
        self.customapp = page.locator('//strong[text()="Custom App"]') 
        self.ca1 = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]') 
        self.ca2 = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-crm-development-company"])[1]') 
        self.ca3 = page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]') 
        self.ca4 = page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]') 
        self.ca5 = page.locator('(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]') 
        self.ca6 = page.locator('(//a[@href="https://www.tranktechnologies.com/e-learning-mobile-app-development-company"])[1]') 
        self.ca7 = page.locator('(//a[text()="Dating App Development"])[1]') 
        self.ca8 = page.locator('(//a[text()="Real Estate"])[1]') 
        self.ca9 = page.locator('(//a[text()="CRM Development USA"])[1]') 
        self.ca=[self.ca1,self.ca2,self.ca3,self.ca4,self.ca5,self.ca6,self.ca7,self.ca8,self.ca9]

    def trading_op_click(self):
        for i in self.trading_options:
            self.verticals.hover()
            self.trading.hover()
            i.click()
            self.page.wait_for_load_state('load')
            self.page.go_back()

    def retail_op_click(self):
        for i in self.re:
            self.verticals.hover()
            self.recom.hover()
            i.click()
            self.page.wait_for_load_state('load')
            self.page.go_back()

    def healthcare_op_click(self):
        for i in self.h:
            self.verticals.hover()
            self.healthcare.hover()
            i.click()
            self.page.wait_for_load_state('load')
            self.page.go_back()

    def fintech_op_click(self):
        for i in self.f:
            self.verticals.hover()
            self.fintech.hover()
            i.click()
            self.page.wait_for_load_state('load')
            self.page.go_back()

    def customapp_op_click(self):
        for i in self.ca:
            self.verticals.hover()
            self.customapp.hover()
            i.click()
            self.page.wait_for_load_state('load')
            self.page.go_back()   

    

