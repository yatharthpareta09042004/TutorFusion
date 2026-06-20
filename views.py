from datetime import datetime
from django.http import HttpResponse
from django.shortcuts import render
import sqlite3
# Create your views here.
def loadpage(request):
    return render(request,"home.html")

def loadaboutpage(request):
    return render(request,"about.html")

def loadtutorsignuppage(request):
    return render(request,"tutorsignup.html")

def loadschoolsignuppage(request):
    return render(request,"schoolsignup.html")

def loadcollegesignuppage(request):
    return render(request,"collegesignup.html")

def loadservicepage(request):
    return render(request,"services.html")

def loadpaymentpage(request):
    return render(request,"payment.html")

def loadloginpage(request):
    return render(request,"login.html")

def loadregistrationpage(request):
    return render(request,"newuser.html")
def loadcontactpage(request):
    return render(request,"contact.html")
def loadloginpage(request):
    return render(request,"login.html")
def loadcompanyloginpage(request):
    return render(request,"companylogin.html")
def loadcompany_dashboardpage(request):
    return render(request,"company_dashboard.html")

def loadschoolstu_dashboardpage(request):
    return render(request, "schoolstu_dashboard.html")

def loadcollegestu_dashboardpage(request):
    return render(request, "collegestu_dashboard.html")
def loadmyprofilepage(request):
    return render(request, "myprofile.html")

def loadmailpage(request):
    return render(request,"mail.html")
def loadtutor_dashboardpage(request):
    return render(request, "tutor_dashboard.html")
def tutorsignupdb(request):
    id = request.POST['id']
    password = request.POST['pass']
    fullname= request.POST['name']
    gender= request.POST['gender']
    contact= request.POST['contact']
    mailid = request.POST['mailid']
    address = request.POST['addr']
    city = request.POST['city']
    pincode = request.POST['pin']
    dob = request.POST['dob']
    qualification = request.POST['quali']
    skillset = request.POST['skills']

    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "insert into tutor values(?,?,?,?,?,?,?,?,?,?,?,?)"
    values = (id, password, fullname, gender, contact, mailid, address, city, pincode, dob, qualification, skillset)
    operation.execute(sql, values)
    con.commit()
    con.close()
    return render(request, "login.html")

def schoolsignupdb(request):
    id = request.POST['id']
    password = request.POST['pass']
    fullname= request.POST['name']
    gender= request.POST['gender']
    contact= request.POST['contact']
    mailid = request.POST['mailid']
    address = request.POST['address']
    city = request.POST['city']
    pincode = request.POST['pincode']
    dob = request.POST['dob']
    schoolname = request.POST['school']
    standard = request.POST['standard']
    medium = request.POST['medium']

    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "insert into schoolstu values(?,?,?,?,?,?,?,?,?,?,?,?,?)"
    values = (id, password, fullname, gender, contact, mailid, address, city, pincode, dob, schoolname, standard,medium)
    operation.execute(sql, values)
    con.commit()
    con.close()
    return render(request, "login.html")

def collegesignupdb(request):
    id = request.POST['id']
    password = request.POST['password']
    fullname= request.POST['name']
    gender= request.POST['gender']
    contact= request.POST['contact']
    mailid = request.POST['mailid']
    address = request.POST['address']
    city = request.POST['city']
    pincode = request.POST['pincode']
    dob = request.POST['dob']
    collegename = request.POST['clgname']
    degreebranch= request.POST['db']
    semester = request.POST['sem']

    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "insert into collegestu values(?,?,?,?,?,?,?,?,?,?,?,?,?)"
    values = (id, password, fullname, gender, contact, mailid, address, city, pincode, dob, collegename,degreebranch,semester)
    operation.execute(sql, values)
    con.commit()
    con.close()
    return render(request, "login.html")

def logindb(request):
    id=request.POST['id']
    request.session['CALL']=id
    response=HttpResponse("")
    response.set_cookie('tutorgen',userid)
    password = request.POST['pass']
    post = request.POST['post']

    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    if(post=='tutor'):
        sql="select * from tutor where id=? and password=?"
        values=(id,password)
        operation.execute(sql,values)
        if (operation.fetchone()):
            return render(request,"tutor_dashboard.html")
        else:
            return render(request,"login.html")
    elif(post=='school student'):
        sql="select * from schoolstu where id=? and password=?"
        values = (id, password)
        operation.execute(sql,values)
        if (operation.fetchone()):
            return render(request, "schoolstu_dashboard.html")
        else:
            return render(request, "login.html")
    elif(post=='college student'):
        sql="select * from collegestu where id=? and password=?"
        values = (id, password)
        operation.execute(sql, values)
        if (operation.fetchone()):
            return render(request, "collegestu_dashboard.html")
        else:
            return render(request, "login.html")
        return render(request,"login.html")
        con.close();

def companylogin(request):
    id=request.POST['id']
    password = request.POST['pass']
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql="select * from companylogin where id=? and password=?"
    values=(id,password)
    operation.execute(sql,values)
    if (operation.fetchone()):
        return render(request,"company_dashboard.html")
    else:
        return render(request,"companylogin.html")


    con.close();

def loadcompanyloginpage(request):
    return render(request, "companylogin.html")


def loadcompanypasswordset(request):
    return render(request, "companypassword.html")
def companypassword(request):
        id = request.POST['id']
        OldPassword = request.POST['opass']
        NewPassword= request.POST['npass']
        ConfirmNewPassword= request.POST['cnpass']
        con = sqlite3.connect("db.sqlite3")
        operation = con.cursor()
        sql = "select * from companylogin where id=? and password=?"
        values = (id, OldPassword)
        operation.execute(sql, values)
        if (operation.fetchone()):
            if (NewPassword == ConfirmNewPassword):
                sql = "update companylogin set password=? where id=?"
                values = (NewPassword, id)
                operation.execute(sql, values)
                con.commit()
                return render(request, "companylogin.html")
            else:
                return render(request, "companypassword.html",{'msg': 'new password and confirm new password doesnt match'})
        else:
            return render(request, "companypassword.html", {'msg1': 'invalid id/old password'})

        con.close()

#companydashboard request
def clonerequest(request):
    return render(request,"viewclonerequest.html")
def loadtutorrequest(request):
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select * from tutororder"
    operation.execute(sql)
    records=operation.fetchall()
    return render(request, "viewclonerequest.html",{'list':records})

#tutor clone order request
def loadtutorclonereqpage(request):
    return render(request,"tutorclonerequest.html")

def loadtutorclonedbpage(request):
    tutorid = request.POST['tid']
    quantity = request.POST['quan']
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "insert into tutororder (tutorid,quantity,orderdate,status) values(?,?,?,?)"
    values = (tutorid, quantity, datetime.now(), "under process")
    operation.execute(sql, values)
    con.commit()
    con.close()
    return render(request, "tutorclonerequest.html")

#tutor pass delete
def loaddeletepasspage(request):
    return render(request,"tutordeletepass.html")

def deletedbcode(request):
    userid = request.POST['id']
    password = request.POST['pass']
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select * from tutor where id=? and password=?"
    values = (userid, password)
    operation.execute(sql, values)
    if (operation.fetchone()):
        sql = "delete   from tutor where id=? and password=?"
        values = (userid, password)
        operation.execute(sql, values)
        con.commit()
        return render(request, "login.html")
    con.close();

#school stu delete account
def loadschdeleteaccpage(request):
    return render(request,"schstudeletepass.html")

def deletedbcode(request):
    userid = request.POST['id']
    password = request.POST['pass']
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select * from schoolstu where id=? and password=?"
    values = (userid, password)
    operation.execute(sql, values)
    if (operation.fetchone()):
        sql = "delete   from schoolstu where id=? and password=?"
        values = (userid, password)
        operation.execute(sql, values)
        con.commit()
        return render(request, "login.html")
    con.close();

#delete college stu account
def loadclgdeleteaccpage(request):
    return render(request,"clgstudeletepass.html")
def deletedbcode(request):
    userid = request.POST['id']
    password = request.POST['pass']
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "select * from collegestu where id=? and password=?"
    values = (userid, password)
    operation.execute(sql, values)
    if (operation.fetchone()):
        sql = "delete   from collegestu where id=? and password=?"
        values = (userid, password)
        operation.execute(sql, values)
        con.commit()
        return render(request, "login.html")
    con.close();

#contact table
def contacttabledb(request):
    name = request.POST['name']
    mailid = request.POST['mail']
    contact = request.POST['contact']
    subject = request.POST['sub']
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()
    sql = "insert into contacttable (name,mailid,contact,subject) values(?,?,?,?)"
    values = (name, mailid,contact,subject)
    operation.execute(sql, values)
    con.commit()
    con.close()
    return render(request, "contact.html")

#tutor password setting
def tutorpassword(request):
    return render(request, "tutorpassword.html")
def LoadTutorPasswordCode(request):
    userid= request.POST['userid']
    oldPassword = request.POST['opass']
    newPassword = request.POST['npass']
    confirmNewPassword = request.POST['cnpass']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()

    sql ="select * from tutor where id=? and password=?"
    values = (userid, oldPassword)
    operation.execute(sql, values)
    if (operation.fetchone()):
        if(newPassword==confirmNewPassword):
            sql = "update tutor set password=? where id=?"
            values = (newPassword, userid)
            operation.execute(sql, values)
            con.commit()
            return render(request, "login.html")
        else:
            return render(request, "tutorpassword.html")
    else:
        return render(request, "tutorpassword.html")

    con.close()

# company password setting
def companypassword(request):
    return render(request, "companypassword.html")
def LoadcompanyPasswordCode(request):
    userid= request.POST['userid']
    oldPassword = request.POST['opass']
    newPassword = request.POST['npass']
    confirmNewPassword = request.POST['cnpass']
    con=sqlite3.connect("db.sqlite3")
    operation=con.cursor()

    sql ="select * from companylogin where id=? and password=?"
    values = (userid, oldPassword)
    operation.execute(sql, values)
    if (operation.fetchone()):
        if(newPassword==confirmNewPassword):
            sql = "update companylogin set password=? where id=?"
            values = (newPassword, userid)
            operation.execute(sql, values)
            con.commit()
            return render(request, "login.html")
        else:
            return render(request, "companypassword.html")
    else:
        return render(request, "companypassword.html")

    con.close()
#schoolstu password setting

def schoolstupassword(request):
        return render(request, "companypassword.html")

def LoadschoolstuPasswordCode(request):
        userid = request.POST['userid']
        oldPassword = request.POST['opass']
        newPassword = request.POST['npass']
        confirmNewPassword = request.POST['cnpass']
        con = sqlite3.connect("db.sqlite3")
        operation = con.cursor()

        sql = "select * from schoolstu where id=? and password=?"
        values = (userid, oldPassword)
        operation.execute(sql, values)
        if (operation.fetchone()):
            if (newPassword == confirmNewPassword):
                sql = "update schoolstu set password=? where id=?"
                values = (newPassword, userid)
                operation.execute(sql, values)
                con.commit()
                return render(request, "login.html")
            else:
                return render(request, "schoolstupassword.html")
        else:
            return render(request, "schoolstupassword.html")

        con.close()

#collegestu password setting
def collegestupassword(request):
    return render(request, "collegestupassword.html")


def LoadcollegestuPasswordCode(request):
    userid = request.POST['userid']
    oldPassword = request.POST['opass']
    newPassword = request.POST['npass']
    confirmNewPassword = request.POST['cnpass']
    con = sqlite3.connect("db.sqlite3")
    operation = con.cursor()

    sql = "select * from collegestu where id=? and password=?"
    values = (userid, oldPassword)
    operation.execute(sql, values)
    if (operation.fetchone()):
        if (newPassword == confirmNewPassword):
            sql = "update collegestu set password=? where id=?"
            values = (newPassword, userid)
            operation.execute(sql, values)
            con.commit()
            return render(request, "login.html")
        else:
            return render(request, "collegestupassword.html")
    else:
        return render(request, "collegestupassword.html")

    con.close()
