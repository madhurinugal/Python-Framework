class footer:
    def __init__(self,page):
        self.page=page

        #Footer - Web Development
        self.w1=page.locator('//a[text()="Web Development"]')
        self.w2=page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
        self.w3=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[7]')
        self.arrow=page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[1]')
        self.sw3=page.locator('//a[text()="Website Development"]')
        self.w4=page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')
        self.w=[self.w1, self.w2,self.w4, self.w3]
        
        #Footer - UI UX Design
        self.ui1=page.locator('//a[text()="UI UX Design"]')
        self.ui2=page.locator('//a[@href="https://www.tranktechnologies.com/mobile-app-design-company"]')
        self.ui3=page.locator('//a[@href="https://www.tranktechnologies.com/responsive-web-design-company"]')
        self.ui4=page.locator('//a[@href="https://www.tranktechnologies.com/brand-identity-design-services-company"]')
        self.ui=[self.ui1,self.ui2,self.ui3,self.ui4]

        #Footer - App Development
        self.ad1 = page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[1]')
        self.ad2 = page.locator('//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]')
        self.ad3 = page.locator('//a[@href="https://www.tranktechnologies.com/android-mobile-app-development-company"]')
        self.android_arrow = page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[2]')
        self.sub1ad3 = page.locator('//a[@href="https://www.tranktechnologies.com/android-app-development-company"]')
        self.sub2ad3 = page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[2]')
        self.ad4 = page.locator('//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"]')
        self.ad5 = page.locator('//a[@href="https://www.tranktechnologies.com/cross-platform-mobile-app-development-company"]')
        self.ad6 = page.locator('//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"]')      
        self.ad = [ self.ad1, self.ad2, self.ad4, self.ad5, self.ad6, self.ad3 ]
        self.subad= [ self.sub1ad3, self.sub2ad3 ]

        #Footer - Graphic Design
        self.gd=page.locator('//a[@href="https://www.tranktechnologies.com/graphic-design-company"]')
        self.gd1=page.locator('//a[@href="https://www.tranktechnologies.com/logo-design-company"]')
        self.gd2=page.locator('//a[@href="https://www.tranktechnologies.com/banner-design-company"]')
        self.gd3=page.locator('//a[@href="https://www.tranktechnologies.com/packaging-design-company"]')
        self.gd4=page.locator('//a[@href="https://www.tranktechnologies.com/business-cards-design-company"]')
        self.gd_list=[self.gd,self.gd1,self.gd2,self.gd3,self.gd4]

        #Footer - Social Media
        self.fb=page.locator('//a[@href="https://www.facebook.com/TrankTechnologies"]')
        self.link=page.locator('//a[@href="https://in.linkedin.com/company/trank-technologies-official"]')
        self.insta=page.locator('//a[@href="https://www.instagram.com/tranktechnologies/"]')
        self.pin=page.locator('//a[@href="https://in.pinterest.com/tranktechnologies12/"]')
        self.twit=page.locator('//a[@href="https://twitter.com/tranktechno"]')
        self.yt=page.locator('//a[@href="https://www.youtube.com/channel/UCWu1Y-tfrXf-Utpaft830Cg"]')
        self.quora=page.locator('//a[@href="https://www.quora.com/profile/Trank-Technologies-1"]')
        self.social= [self.fb, self.link, self.insta, self.pin, self.twit, self.yt, self.quora]
 
    def footer_op1(self):
        for i in self.w:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
        self.arrow.click()
        with self.page.context.expect_page() as new_page_info:
            self.sw3.click()
        new_tab = new_page_info.value
        new_tab.wait_for_load_state("load")
        new_tab.close()

    def footer_op2(self):
        for i in self.ui:
            i.click()
            self.page.wait_for_load_state('load')
            self.page.go_back()

    def footer_op3(self):
        for i in self.ad:
            i.click()
            self.page.wait_for_load_state('load')
            self.page.go_back()
        self.android_arrow.click()
        for j in self.subad:  
            with self.page.context.expect_page() as new_page_info:
                j.click()
            new_tab = new_page_info.value
            new_tab.wait_for_load_state("load")
            new_tab.close()


    def footer_op4(self):
        for i in self.gd_list:
            i.click()
            self.page.wait_for_load_state('load')
            self.page.go_back()

    def footer_social(self):
        for i in self.social:
            with self.page.context.expect_page() as new_page_info:
                i.click()
            new_tab = new_page_info.value
            new_tab.wait_for_load_state("load")
            new_tab.close()


    


        


 


        