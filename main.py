# -*- coding: utf-8 -*-
"""
Created on 4/12/2020 - 15/1/2021

@authors: Daniela Marques, 59939, MIEF
          Gonçalo Marujo, 60101, MIEF
          Iara Gonçalves, 60259, MIEF
"""

from office import Office

# Definition of Constants

# Command Section

EXIT        = "exit"
HELP        = "help"
REGISTER    = "register"
LISTUSERS   = "listusers"
UPLOAD      = "upload"
READ        = "read"
WRITE       = "write"
GRANT       = "grant"
USERDOCS    = "userdocs"
TOPLEAKED   = "topleaked"
TOPGRANTERS = "topgranters"
END         = "Bye!"

# Help Section

HELP_REGISTER    = "register - registers a new user"
HELP_LISTUSERS   = "listusers - list all registered users"
HELP_UPLOAD      = "upload - upload a document"
HELP_READ        = "read - read a document"
HELP_WRITE       = "write - write a document"
HELP_GRANT       = "grant - grant access to a document"
HELP_USERDOCS    = "userdocs - list the documents of an user"
HELP_TOPLEAKED   = "topleaked - list the top 10 documents with more grants"
HELP_TOPGRANTERS = "topgranters - list the top 10 users that have given more grants"
HELP_HELP        = "help - shows the available commands"
HELP_EXIT        = "exit - terminates the execution of the program"

# Error Section

UNKOWN_COMMAND          = "Unknown command. Type help to see available commands."
USER_ALREADY_ASSIGNED   = "Identifier %s is already assigned to another user."
NO_REGISTERED_USERS     = "There are no registered users."
USER_NOT_REGISTERED     = "Not a registered user."
DOCUMENT_ALREADY_EXISTS = "Document %s already exists in the user account."
INSUFICIENT_SECURITY    = "Insufficient security clearance."
DOCUMENT_DOES_NOT_EXIST = "Document %s does not exist in the user account."
ALREADY_HAS_ACCESS      = "Already has access to document %s."
NO_REGISTERED_DOCUMENTS = "There are no documents."
NO_LEAKED_DOCUMENTS     = "There are no leaked documents."
NO_GRANTS_GIVEN         = "No user has given grants."

# Success Section

USER_WAS_REGISTERED   = "User %s was registered."
DOCUMENT_WAS_UPLOADED = "Document %s was uploaded."
DOCUMENT_WAS_UPDATED  = "Document %s was updated."
READ_DESCRIPTION      = "Document: %s"
ACCESS_GRANTED        = "Access to document %s has been granted."

# Information Section

NO_GRANTS   = "There are no grants."
NO_ACCESSES = "There are no accesses."


# Auxiliar Functions

def next_command():
    """
    next_command : str [command] -> str [command]     
    Description: Receives and returns the next command to execute.   
    Examples: next_command(register) -> register; next_command(help) -> help    
    """ 
    command = input()
    return command

def help_io():
    """
    Description: Shows the available commands.
    """
    print(HELP_REGISTER)
    print(HELP_LISTUSERS)
    print(HELP_UPLOAD)
    print(HELP_READ)
    print(HELP_WRITE)
    print(HELP_GRANT)
    print(HELP_USERDOCS)
    print(HELP_TOPLEAKED)
    print(HELP_TOPGRANTERS)
    print(HELP_HELP)
    print(HELP_EXIT)

def level_int(level):
    """
    level_int : str [level] -> int [security_level]
    Description: Matches each security level to an integer value. 
    Examples: level_int(official) -> 1; level_int(topsecret) -> 4
    """
    LEVELS = ("official", "confidential", "secret", "topsecret")
    for i in range(0, len(LEVELS)):
        if LEVELS[i] == level:
            security_level = i
    return security_level  

def register_io(office):
    """
    Description: Registers a new user.
    """
    username = input()
    security_level = input() 
    
    if not office.user_exists(username): 
        office.add_user(username, level_int(security_level))
        print(USER_WAS_REGISTERED % (username))
    else:
        print(USER_ALREADY_ASSIGNED % (username))
    
    
def listusers_io(office):
    """
    Description: Lists registered users.
    """
    if office.number_users() == 0:
        print(NO_REGISTERED_USERS)
    else:
        for n in office.list_users():
            print(n.get_name(), n.get_security_level())
    
    
def upload_io(office):
    """
    Description: Uploads a new document.
    """
    document_name = input()
    document_manager = input()
    security_level = input()
    description = input()    
    
    
    if not office.user_exists(document_manager):
        print(USER_NOT_REGISTERED)
    elif office.doc_exists_manager_account(document_name, document_manager):
        print(DOCUMENT_ALREADY_EXISTS % (document_name))
    elif office.lower_security_level(document_manager, level_int(security_level)):
        print (INSUFICIENT_SECURITY)
    else:
        office.add_document(document_name, document_manager, level_int(security_level), description) 
        print(DOCUMENT_WAS_UPLOADED % (document_name))
  
  
def write_io(office):
    """
    Description: Updates the document's description.
    """
    document_name = input()
    document_manager = input()  
    updater_user = input()
    new_description = input()  
     
    if not office.user_exists(document_manager) or not office.user_exists(updater_user):
        print(USER_NOT_REGISTERED)
    elif not office.doc_exists_manager_account(document_name, document_manager):
        print(DOCUMENT_DOES_NOT_EXIST % (document_name))
    else:
        if not office.user_has_access(updater_user, document_manager, document_name):
            print(INSUFICIENT_SECURITY)
        else:
            office.write_document(document_name, updater_user, document_manager, new_description)
            print(DOCUMENT_WAS_UPDATED % (document_name))
            
            
def read_io(office):
    """
    Description: Reads a document's description.
    """
    document_name = input()
    document_manager = input()
    reader_user = input()
    
    if not office.user_exists(document_manager) or not office.user_exists(reader_user):
        print(USER_NOT_REGISTERED)
    elif not office.doc_exists_manager_account(document_name, document_manager):
        print(DOCUMENT_DOES_NOT_EXIST % (document_name))
    else:
        if not office.user_has_access(reader_user, document_manager, document_name):
            print(INSUFICIENT_SECURITY)
        else:
            description = office.read_document(document_name, reader_user, document_manager)
            print(READ_DESCRIPTION % description)
    
    
def grant_io(office):
    """
    Description: A document manager grants access to another user with 
                 insufficient security clearance.
    """
    document_name = input()
    document_manager = input()
    access_user = input()
    
  
    if not office.user_exists(document_manager) or not office.user_exists(access_user):
        print(USER_NOT_REGISTERED)
    elif not office.doc_exists_manager_account(document_name, document_manager):
        print(DOCUMENT_DOES_NOT_EXIST % (document_name))
    elif office.user_has_access(access_user, document_manager, document_name):
        print(ALREADY_HAS_ACCESS % (document_name))
    else:
        office.grant(access_user, document_manager, document_name)
        print(ACCESS_GRANTED % (document_name))
        
        
def userdocs_io(office):
    """
    Description: Lists the documents of a user. 
    """
    username = input()
    
    if not office.user_exists(username):
        print(USER_NOT_REGISTERED)
    elif not office.manages_documents(username):
        print(NO_REGISTERED_DOCUMENTS)
    else:
        managing_documents = office.managing_documents_sorted_by_level(username)
        for d in managing_documents:
            print(d.get_name(), d.get_security_level(), d.number_accesses(), d.number_grants())
            if d.number_accesses() == 0:
                print(NO_ACCESSES)
            else:
                print(d.msg_accesses())
            if d.number_grants() == 0:
                print(NO_GRANTS)
            else:
                print(d.msg_grants())
    
    
def topleaked_io(office):
    """
    Description: Lists the top 10 documents that were “leaked”.
    """
    if len(office.top_leaked()) == 0:
        print(NO_LEAKED_DOCUMENTS)
    else:
        for d in office.top_leaked():
            print(d.get_name(), d.get_manager(), d.get_security_level(), d.number_accesses(), d.number_grants())
    
def topgranters_io(office):
    """
    Description: Lists the top 10 users with more grants given to 
                 lower security users.
    """
    if len(office.top_granters()) == 0:
        print(NO_GRANTS_GIVEN)
    else:
        for u in office.top_granters():
            print(u.get_name(), u.get_security_level(), u.number_managing_documents(), u.number_grants_given())

# Command Interpreter

def main():   
    """
    Description: Command interpreter
    """

    command = next_command()
    office = Office()
    
    while command != EXIT:        
        if command == HELP:
            help_io()
            
        elif command == REGISTER:
            register_io(office)
        
        elif command == LISTUSERS:
            listusers_io(office)
         
        elif command == UPLOAD:
            upload_io(office)
        
        elif command == WRITE:
            write_io(office)
            
        elif command == READ:
            read_io(office)
            
        elif command == GRANT:
            grant_io(office)
            
        elif command == USERDOCS:
            userdocs_io(office)
            
        elif command == TOPLEAKED:
            topleaked_io(office)
            
        elif command == TOPGRANTERS:
            topgranters_io(office)
              
        else:
            print(UNKOWN_COMMAND)
        
        command = next_command()
                
    print(END)
    
main()