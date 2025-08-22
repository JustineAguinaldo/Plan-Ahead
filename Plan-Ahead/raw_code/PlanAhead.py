# This is are the modules that we imported
from kivymd.uix.list import ThreeLineAvatarIconListItem, ILeftBodyTouch, IRightBodyTouch
from kivymd.uix.button import MDRoundFlatButton, MDFillRoundFlatButton
from kivy.properties import NumericProperty, StringProperty
from kivy.uix.screenmanager import ScreenManager, Screen
from kivymd.uix.picker import MDDatePicker, MDTimePicker
from kivy.properties import ObjectProperty
from kivymd.uix.button import MDIconButton
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.snackbar import Snackbar
from kivymd.uix.dialog import MDDialog
from datetime import datetime
from kivy.lang import Builder
from kivymd.app import MDApp
import sqlite3


# This class will be our first screen upon opening the application
class LoadingScreen(Screen):
    # This function will set the theme and palette of the entire window
    def EnterApp(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Black"


# To class will create the list for the display of plan from the database
class SchoolList(ThreeLineAvatarIconListItem):
    icon = StringProperty('folder-account')
    icon1 = StringProperty("delete")
    index = NumericProperty()
    name = StringProperty()

    # This function will delete the plan that the user wanted
    def deletePlan(self):
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will delete the selected plan to the database
        controlDB.execute(f'DELETE from school WHERE id = {self.index}')
        planAheadDB.commit()
        planAheadDB.close()  # close connection to the database
        # This will remove the widget or the list of the deleted plan to the school window
        MDApp.get_running_app().root.get_screen("main").ids.school_content.remove_widget(self)
        # This will display a Snackbar once the delete operation is successful
        Snackbar(text="Successfully deleted. Task Completed").open()


# To class will create the list for the display of plan from the database
class WorkList(ThreeLineAvatarIconListItem):
    icon = StringProperty('folder-account')
    icon1 = StringProperty("delete")
    index = NumericProperty()

    # This function will delete the plan that the user wanted
    def deletePlan(self):
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will delete the selected plan to the database
        controlDB.execute(f'DELETE from work WHERE id = {self.index}')
        planAheadDB.commit()
        planAheadDB.close()  # close connection to the database
        # This will remove the widget or the list of the deleted plan to the work window
        MDApp.get_running_app().root.get_screen("main").ids.work_content.remove_widget(self)
        # This will display a Snackbar once the delete operation is successful
        Snackbar(text="Successfully deleted. Task Completed").open()


# To class will create the list for the display of plan from the database
class LifestyleList(ThreeLineAvatarIconListItem):
    icon = StringProperty('folder-account')
    icon1 = StringProperty("delete")
    index = NumericProperty()

    # This function will delete the plan that the user wanted
    def deletePlan(self):
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will delete the selected plan to the database
        controlDB.execute(f'DELETE from lifestyle WHERE id = {self.index}')
        planAheadDB.commit()
        planAheadDB.close()  # close connection to the database
        # This will remove the widget or the list of the deleted plan to the lifestyle window
        MDApp.get_running_app().root.get_screen("main").ids.lifestyle_content.remove_widget(self)
        # This will display a Snackbar once the delete operation is successful
        Snackbar(text="Successfully deleted. Task Completed").open()


# To class will create the list for the display of plan from the database
class OthersList(ThreeLineAvatarIconListItem):
    icon = StringProperty('folder-account')
    icon1 = StringProperty("delete")
    index = NumericProperty()

    # This function will delete the plan that the user wanted
    def deletePlan(self):
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will delete the selected plan to the database
        controlDB.execute(f'DELETE from others WHERE id = {self.index}')
        planAheadDB.commit()
        planAheadDB.close()  # close connection to the database
        # This will remove the widget or the list of the deleted plan to the others window
        MDApp.get_running_app().root.get_screen("main").ids.others_content.remove_widget(self)
        # This will display a Snackbar once the delete operation is successful
        Snackbar(text="Successfully deleted. Task Completed").open()


# This class will change the left icon of our list of plans
class IconLeftIcon(ILeftBodyTouch, MDIconButton):
    pass


# This class will change the right icon of our list of plans
class IconRightIcon(IRightBodyTouch, MDIconButton):
    pass


# This class contains the details of our main screen
class MainScreen(Screen):
    index = NumericProperty()

    # This function will run once the app passes from the first window
    def on_enter(self, *args):
        # The following lines of codes will control the display of plans in or different screens or windows
        self.ids.school_content.clear_widgets()  # this will clear the existing widgets
        collected_data = []  # initial list
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will create a table school to our database if it does not exist in there
        controlDB.execute('CREATE TABLE IF NOT EXISTS school(id integer unique primary key autoincrement, '
                          'plantext, datetext, timeinteger)')
        # This will select items from our database
        displayPlan = controlDB.execute("SELECT id, plantext, datetext, timeinteger from school")
        rows = displayPlan.fetchall()  # gets all the available data
        for row in rows:
            collected_data.append(row)
        collect = collected_data
        # Commit changes
        planAheadDB.commit()
        # print(collect)
        for info in collect:
            # This will add the widget as a ThreeLineAvatarIconListItem
            school_list = SchoolList(index=info[0], text=f'Plan | {info[1]}',
                                     secondary_text=f'Date | {info[2]}', tertiary_text=f'Time | {info[3]}')
            self.ids.school_content.add_widget(school_list)

        # --------------------------------------------------------------------------------------------------

        self.ids.work_content.clear_widgets()  # this will clear the existing widgets
        collected_data = []  # initial list
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will create a table work to our database if it does not exist in there
        controlDB.execute('CREATE TABLE IF NOT EXISTS work(id integer unique primary key autoincrement, '
                          'plantext, datetext, timeinteger)')
        # This will select items from our database
        displayPlan = controlDB.execute("SELECT id, plantext, datetext, timeinteger from work")
        rows = displayPlan.fetchall()  # gets all the available data
        for row in rows:
            collected_data.append(row)
        collect = collected_data
        # Commit changes
        planAheadDB.commit()
        # print(collect)
        for info in collect:
            # This will add the widget as a ThreeLineAvatarIconListItem
            work_list = WorkList(index=info[0], text=f'Plan | {info[1]}', secondary_text=f'Date | {info[2]}',
                                 tertiary_text=f'Time | {info[3]}')
            self.ids.work_content.add_widget(work_list)

        # --------------------------------------------------------------------------------------------------

        self.ids.lifestyle_content.clear_widgets()   # this will clear the existing widgets
        collected_data = []  # initial list
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will create a table lifestyle to our database if it does not exist in there
        controlDB.execute('CREATE TABLE IF NOT EXISTS lifestyle(id integer unique primary key autoincrement, '
                          'plantext, datetext, timeinteger)')
        # This will select items from our database
        displayPlan = controlDB.execute("SELECT id, plantext, datetext, timeinteger from lifestyle")
        rows = displayPlan.fetchall()  # gets all the available data
        for row in rows:
            collected_data.append(row)
        collect = collected_data
        planAheadDB.commit()
        # print(collect)
        for info in collect:
            # This will add the widget as a ThreeLineAvatarIconListItem
            lifestyle_list = LifestyleList(index=info[0], text=f'Plan | {info[1]}', secondary_text=f'Date | {info[2]}',
                                           tertiary_text=f'Time | {info[3]}')
            self.ids.lifestyle_content.add_widget(lifestyle_list)

        # --------------------------------------------------------------------------------------------------

        self.ids.others_content.clear_widgets()  # this will clear the existing widgets
        collected_data = []  # initial list
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will create a table others to our database if it does not exist in there
        controlDB.execute('CREATE TABLE IF NOT EXISTS others(id integer unique primary key autoincrement, '
                          'plantext, datetext, timeinteger)')
        # This will select items from our database
        displayPlan = controlDB.execute("SELECT id, plantext, datetext, timeinteger from others")
        rows = displayPlan.fetchall()  # gets all the available data
        for row in rows:
            collected_data.append(row)
        collect = collected_data
        planAheadDB.commit()
        # print(collect)
        for info in collect:
            # This will add the widget as a ThreeLineAvatarIconListItem
            others_list = OthersList(index=info[0], text=f'Plan | {info[1]}', secondary_text=f'Date | {info[2]}',
                                     tertiary_text=f'Time | {info[3]}')
            self.ids.others_content.add_widget(others_list)

        # --------------------------------------------------------------------------------------------------


# This class will keep track of our screens
class WindowManager(ScreenManager):
    pass


# This class is for details in our navigation drawer
class ContentNavigationDrawer(BoxLayout):
    screenManager = ObjectProperty()
    navigationDrawer = ObjectProperty()


# This class will create the school screen where user can enter their plan
class UserSchoolPlanWindow(Screen):
    myDialog = None

    # This function will get the user's input and insert it to the database
    def getUserDatabase(self, *args):
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will create a table school to our database if it does not exist in there
        controlDB.execute('CREATE TABLE IF NOT EXISTS school(id integer unique primary key autoincrement,'
                          'plantext,datetext,timeinteger)')
        # This will insert the user's input to our database
        insert = 'INSERT INTO school(plantext, datetext, timeinteger) VALUES (?,?,?)'
        controlDB.execute(insert, (self.userEnterPlan, self.userEnterDate, self.userEnterTime))
        planAheadDB.commit()
        planAheadDB.close()  # close connection to the database
        return controlDB

    # This function will control the user while entering his/her input to the database
    def addUserTask(self):
        # A condition where the text fields are not completely field
        if self.ids.userPlan.text == '' or self.ids.userDate.text == '' or self.ids.userTime.text == '':
            self.alertUser()
        else:
            self.userEnterPlan = self.ids.userPlan.text
            self.userEnterDate = self.ids.userDate.text
            self.userEnterTime = self.ids.userTime.text
            self.getUserDatabase()
            try:
                checkTime = datetime.strptime(self.userEnterTime, "%I:%M:%S %p")
                checkTime1 = checkTime.strftime("%I:%M %p")

            except Exception as time:
                print(time)
                return
            # This will display when the user successfully entered his/her plan
            Snackbar(text="Successfully Added").open()
            self.userReset()
            self.manager.current = "main"

    # This function will get the current date and display a date picker
    def userDatePicker(self):
        datePicker = MDDatePicker()
        datePicker.bind(on_save=self.getTheDate)
        datePicker.open()

    # This function will get the date that the user has chosen
    def getTheDate(self, instance, value, date_range):

        date = value
        self.ids.userDate.text = str(date.strftime("%a, %B %d, %Y"))

    # This function will display a time picker
    def userTimePicker(self):
        timePicker = MDTimePicker()
        timePicker.bind(time=self.getTheTime)
        timePicker.open()

    # This function will get the time that the user has chosen
    def getTheTime(self, instance, time):
        self.ids.userTime.text = str(time.strftime("%I:%M:%S %p"))

    # This function will alert the user if he/she has not filled the required fields
    def alertUser(self):
        if not self.myDialog:
            self.myDialog = MDDialog(
                title="[color=8ba4b6]Oh no![/color]", text="Incomplete details",
                size_hint=(0.4, 0.4), buttons=[
                    MDRoundFlatButton(
                        text="CANCEL", text_color=[1, 1, 1, 1],
                        on_release=self.userCancel
                    ),
                    MDFillRoundFlatButton(

                        text="IGNORE",
                        on_release=self.userIgnore
                    ),
                ],
            )

            self.myDialog.ids["text"].text_color = [1, 1, 1, 1]
        self.myDialog.open()

    # This function will an option for the user in canceling for his previous actions
    def userCancel(self, *args):
        self.myDialog.dismiss()

    # This function will be an option for the user in dismissing the window
    def userIgnore(self, *args):
        self.userReset()
        self.myDialog.dismiss()
        self.manager.current = "main"

    # This function will clear the text fields
    def userReset(self):
        self.ids.userPlan.text = ""
        self.ids.userDate.text = ""
        self.ids.userTime.text = ""


# This class will create the work screen where user can enter their plan
class UserWorkPlanWindow(Screen):
    myDialog = None

    # This function will get the user's input and insert it to the database
    def getUserDatabase(self, *args):
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will create a table work to our database if it does not exist in there
        controlDB.execute('CREATE TABLE IF NOT EXISTS work(id integer unique primary key autoincrement,'
                          'plantext,datetext,timeinteger)')
        # This will insert the user's input to our database
        insert = 'INSERT INTO work(plantext, datetext, timeinteger) VALUES (?,?,?)'
        controlDB.execute(insert, (self.userEnterPlan, self.userEnterDate, self.userEnterTime))
        planAheadDB.commit()
        planAheadDB.close()  # close connection to the database
        return controlDB

    # This function will control the user while entering his/her input to the database
    def addUserTask(self):
        # A condition where the text fields are not completely field
        if self.ids.userPlan.text == '' or self.ids.userDate.text == '' or self.ids.userTime.text == '':
            self.alertUser()
        else:
            self.userEnterPlan = self.ids.userPlan.text
            self.userEnterDate = self.ids.userDate.text
            self.userEnterTime = self.ids.userTime.text
            self.getUserDatabase()
            try:
                checkTime = datetime.strptime(self.userEnterTime, "%I:%M:%S %p")
                checkTime1 = checkTime.strftime("%I:%M %p")

            except Exception as time:
                print(time)
                return
            # This will display when the user successfully entered his/her plan
            Snackbar(text="Successfully Added").open()
            self.userReset()
            self.manager.current = "main"

    # This function will get the current date and display a date picker
    def userDatePicker(self):
        datePicker = MDDatePicker()
        datePicker.bind(on_save=self.getTheDate)
        datePicker.open()

    # This function will get the date that the user has chosen
    def getTheDate(self, instance, value, date_range):

        date = value
        self.ids.userDate.text = str(date.strftime("%a, %B %d, %Y"))

    # This function will display a time picker
    def userTimePicker(self):
        timePicker = MDTimePicker()
        timePicker.bind(time=self.getTheTime)
        timePicker.open()

    # This function will get the time that the user has chosen
    def getTheTime(self, instance, time):
        self.ids.userTime.text = str(time.strftime("%I:%M:%S %p"))

    # This function will alert the user if he/she has not filled the required fields
    def alertUser(self):
        if not self.myDialog:
            self.myDialog = MDDialog(
                title="[color=8ba4b6]Oh no![/color]", text="Incomplete details",
                size_hint=(0.4, 0.4), buttons=[
                    MDRoundFlatButton(
                        text="CANCEL", text_color=[1, 1, 1, 1],
                        on_release=self.userCancel
                    ),
                    MDFillRoundFlatButton(

                        text="IGNORE",
                        on_release=self.userIgnore
                    ),
                ],
            )

            self.myDialog.ids["text"].text_color = [1, 1, 1, 1]
        self.myDialog.open()

    # This function will an option for the user in canceling for his previous actions
    def userCancel(self, *args):
        self.myDialog.dismiss()

    # This function will be an option for the user in dismissing the window
    def userIgnore(self, *args):
        self.userReset()
        self.myDialog.dismiss()
        self.manager.current = "main"

    # This function will clear the text fields
    def userReset(self):
        self.ids.userPlan.text = ""
        self.ids.userDate.text = ""
        self.ids.userTime.text = ""


# This class will create the lifestyle screen where user can enter their plan
class UserLifestylePlanWindow(Screen):
    myDialog = None

    # This function will get the user's input and insert it to the database
    def getUserDatabase(self, *args):
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will create a table lifestyle to our database if it does not exist in there
        controlDB.execute('CREATE TABLE IF NOT EXISTS lifestyle(id integer unique primary key autoincrement,'
                          'plantext,datetext,timeinteger)')
        # This will insert the user's input to our database
        insert = 'INSERT INTO lifestyle(plantext, datetext, timeinteger) VALUES (?,?,?)'
        controlDB.execute(insert, (self.userEnterPlan, self.userEnterDate, self.userEnterTime))
        planAheadDB.commit()
        planAheadDB.close()  # close connection to the database
        return controlDB

    # This function will control the user while entering his/her input to the database
    def addUserTask(self):
        # This function will control the user while entering his/her input to the database
        if self.ids.userPlan.text == '' or self.ids.userDate.text == '' or self.ids.userTime.text == '':
            self.alertUser()
        else:
            self.userEnterPlan = self.ids.userPlan.text
            self.userEnterDate = self.ids.userDate.text
            self.userEnterTime = self.ids.userTime.text
            self.getUserDatabase()
            try:
                checkTime = datetime.strptime(self.userEnterTime, "%I:%M:%S %p")
                checkTime1 = checkTime.strftime("%I:%M %p")

            except Exception as time:
                print(time)
                return
            # This will display when the user successfully entered his/her plan
            Snackbar(text="Successfully Added").open()
            self.userReset()
            self.manager.current = "main"

    # This function will get the current date and display a date picker
    def userDatePicker(self):
        datePicker = MDDatePicker()
        datePicker.bind(on_save=self.getTheDate)
        datePicker.open()

    # This function will get the date that the user has chosen
    def getTheDate(self, instance, value, date_range):

        date = value
        self.ids.userDate.text = str(date.strftime("%a, %B %d, %Y"))

    # This function will display a time picker
    def userTimePicker(self):
        timePicker = MDTimePicker()
        timePicker.bind(time=self.getTheTime)
        timePicker.open()

    # This function will get the time that the user has chosen
    def getTheTime(self, instance, time):
        self.ids.userTime.text = str(time.strftime("%I:%M:%S %p"))

    # This function will alert the user if he/she has not filled the required fields
    def alertUser(self):
        if not self.myDialog:
            self.myDialog = MDDialog(
                title="[color=8ba4b6]Oh no![/color]", text="Incomplete details",
                size_hint=(0.4, 0.4), buttons=[
                    MDRoundFlatButton(
                        text="CANCEL", text_color=[1, 1, 1, 1],
                        on_release=self.userCancel
                    ),
                    MDFillRoundFlatButton(

                        text="IGNORE",
                        on_release=self.userIgnore
                    ),
                ],
            )

            self.myDialog.ids["text"].text_color = [1, 1, 1, 1]
        self.myDialog.open()

    # This function will an option for the user in canceling for his previous actions
    def userCancel(self, *args):
        self.myDialog.dismiss()

    # This function will be an option for the user in dismissing the window
    def userIgnore(self, *args):
        self.userReset()
        self.myDialog.dismiss()
        self.manager.current = "main"

    # This function will clear the text fields
    def userReset(self):
        self.ids.userPlan.text = ""
        self.ids.userDate.text = ""
        self.ids.userTime.text = ""


# This class will create the others screen where user can enter their plan
class UserOthersPlanWindow(Screen):
    myDialog = None

    # This function will get the user's input and insert it to the database
    def getUserDatabase(self, *args):
        # This will connect the function to the database
        planAheadDB = sqlite3.connect("PlanAhead.db")
        controlDB = planAheadDB.cursor()
        # This will create a table others to our database if it does not exist in there
        controlDB.execute('CREATE TABLE IF NOT EXISTS others(id integer unique primary key autoincrement,'
                          'plantext,datetext,timeinteger)')
        # This will insert the user's input to our database
        insert = 'INSERT INTO others(plantext, datetext, timeinteger) VALUES (?,?,?)'
        controlDB.execute(insert, (self.userEnterPlan, self.userEnterDate, self.userEnterTime))
        planAheadDB.commit()
        planAheadDB.close()  # close connection to the database
        return controlDB

    # This function will control the user while entering his/her input to the database
    def addUserTask(self):
        # This function will control the user while entering his/her input to the database
        if self.ids.userPlan.text == '' or self.ids.userDate.text == '' or self.ids.userTime.text == '':
            self.alertUser()
        else:
            self.userEnterPlan = self.ids.userPlan.text
            self.userEnterDate = self.ids.userDate.text
            self.userEnterTime = self.ids.userTime.text
            self.getUserDatabase()
            try:
                checkTime = datetime.strptime(self.userEnterTime, "%I:%M:%S %p")
                checkTime1 = checkTime.strftime("%I:%M %p")

            except Exception as time:
                print(time)
                return
            # This will display when the user successfully entered his/her plan
            Snackbar(text="Successfully Added").open()
            self.userReset()
            self.manager.current = "main"

    # This function will get the current date and display a date picker
    def userDatePicker(self):
        datePicker = MDDatePicker()
        datePicker.bind(on_save=self.getTheDate)
        datePicker.open()

    # This function will get the date that the user has chosen
    def getTheDate(self, instance, value, date_range):

        date = value
        self.ids.userDate.text = str(date.strftime("%a, %B %d, %Y"))

    # This function will display a time picker
    def userTimePicker(self):
        timePicker = MDTimePicker()
        timePicker.bind(time=self.getTheTime)
        timePicker.open()

    # This function will get the time that the user has chosen
    def getTheTime(self, instance, time):
        self.ids.userTime.text = str(time.strftime("%I:%M:%S %p"))

    # This function will alert the user if he/she has not filled the required fields
    def alertUser(self):
        if not self.myDialog:
            self.myDialog = MDDialog(
                title="[color=8ba4b6]Oh no![/color]", text="Incomplete details",
                size_hint=(0.4, 0.4), buttons=[
                    MDRoundFlatButton(
                        text="CANCEL", text_color=[1, 1, 1, 1],
                        on_release=self.userCancel
                    ),
                    MDFillRoundFlatButton(

                        text="IGNORE",
                        on_release=self.userIgnore
                    ),
                ],
            )

            self.myDialog.ids["text"].text_color = [1, 1, 1, 1]
        self.myDialog.open()

    # This function will an option for the user in canceling for his previous actions
    def userCancel(self, *args):
        self.myDialog.dismiss()

    # This function will be an option for the user in dismissing the window
    def userIgnore(self, *args):
        self.userReset()
        self.myDialog.dismiss()
        self.manager.current = "main"

    # This function will clear the text fields
    def userReset(self):
        self.ids.userPlan.text = ""
        self.ids.userDate.text = ""
        self.ids.userTime.text = ""


# This class is our main class that builds the whole gui
class PlanAhead(MDApp):
    # This is a kivyMD build in method
    def build(self):
        self.title = "Plan Ahead"
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "BlueGray"
        self.theme_cls.accent_palette = "BlueGray"
        return Builder.load_file("plan.kv")


# This will directly execute the below code once the program was started
if __name__ == '__main__':
    PlanAhead().run()
