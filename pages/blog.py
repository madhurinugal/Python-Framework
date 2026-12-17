class blog:
    def __init__(self,page):
        self.page=page

        # Blog - Categories
        self.bl=page.locator('(//a[text()="Blog"])[1]').click() 
        self.c1=page.locator('(//a[text()="App Development"])[3]')
        self.c2=page.locator('(//a[text()="Artificial Intelligence"])[3]')
        self.c3=page.locator('//a[text()="Content Marketing"]')
        self.c4=page.locator('(//a[text()="CRM Development"])[3]')
        self.c5=page.locator('(//a[text()="Digital Marketing"])[2]')
        self.c6=page.locator('(//a[text()="ECommerce Development"])[5]')
        self.c7=page.locator('(//a[text()="Email Marketing"])[2]')
        self.c8=page.locator('(//a[text()="Graphic Design"])[3]')
        self.c9=page.locator('//a[text()="Software & IT Company"]')
        self.c10=page.locator('(//a[text()="Software Development"])[2]')
        self.c11=page.locator('(//a[text()="UI UX Design"])[6]')
        self.c12=page.locator('(//a[text()="Web Development"])[6]')
        self.c =[self.c1,self.c2,self.c3,self.c4,self.c5,self.c6,self.c7,self.c8,self.c9,self.c10,self.c11,self.c12]

    # def blog_op_click(self):        
    #     for i in self.c:
    #         i.click()
    #         self.page.wait_for_load_state('load')
    #         self.page.go_back()
     
