class technologies:
    def __init__(self,page):
        self.page=page

        # Technologies - eCommerce Development
        self.technologies = page.locator('(//a[text()="Technologies"])[1]')
        self.tech = page.locator('//strong[text()="eCommerce Development"]')
        self.th1 = page.locator('//a[text()="Magento Development"]')
        self.th2 = page.locator('(//a[text()="Opencart Development"])[1]')
        self.th3 = page.locator('(//a[text()="Codeigniter Development"])[1]')
        self.th4 = page.locator('(//a[text()="WordPress Development"])[1]')
        self.th5 = page.locator('(//a[text()="Big Commerce"])[1]')
        self.th6 = page.locator('(//a[text()="Shopify Development"])[1]')
        self.th7 = page.locator('(//a[text()="CS-Cart Development"])[1]')
        self.th8 = page.locator('(//a[text()="Node JS Development"])[1]')
        self.th9 = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.th10 = page.locator('(//a[text()="Woo Commerce"])[1]')
        self.th11 = page.locator('(//a[text()="Laravel Development"])[1]')
        self.th12 = page.locator('(//a[text()="Prestashop Development"])[1]')
        self.th13 = page.locator('(//a[text()="Drupal Development"])[1]')
        self.th14 = page.locator('(//a[text()="Wix Development"])[1]')
        self.th15 = page.locator('(//a[text()="Joomla Development"])[1]')
        self.th16 = page.locator('(//a[text()="React JS Development"])[1]')
        self.th17 = page.locator('(//a[text()="Express JS Development"])[1]')
        self.th = (self.th1, self.th2, self.th3, self.th4, self.th5, self.th6, self.th7, self.th8, self.th9, self.th10, self.th11, self.th12, self.th13, self.th14, self.th15, self.th16, self.th17)

        # Technologies - Mobile App Development
        self.mad = page.locator('//strong[text()="Mobile App Development"]')
        self.md1=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.md2=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        self.md3=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
        self.md4=page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        self.md5=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.md6=page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        self.md7=page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.md8=page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')
        self.md=[self.md1,self.md2,self.md3,self.md4,self.md5,self.md6,self.md7,self.md8]


    # Technologies - Artificial Intelligence
        self.technologies = page.locator('(//a[text()="Technologies"])[1]')
        self.ai = page.locator('//strong[text()="Artificial Intelligence"]')


    def ecomdev_op_click(self):
        for i in self.th:
            self.technologies.hover()
            self.tech.hover()
            i.click()
            self.page.wait_for_load_state('load')
            self.page.go_back()

    def mobdev_op_click(self):
        for i in self.md:
            self.technologies.hover()
            self.mad.hover()
            i.click()
            self.page.wait_for_load_state('load')
            self.page.go_back()

    def ai_op_click(self):
        self.technologies.hover()
        self.ai.click()
        self.page.wait_for_load_state('load')
        # self.page.go_back()
        