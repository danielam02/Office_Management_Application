# -*- coding: utf-8 -*-
"""
Created on 4/12/2020 - 15/1/2021

@authors: Daniela Marques, 59939, MIEF
          Gonçalo Marujo, 60101, MIEF
          Iara Gonçalves, 60259, MIEF
"""

class Document:
    """
    Class that represents a document.
    
    Attributes:
        self.doc_name : str
            Document's name
        self.doc_manager : str
            Document's manager
        self.security_level : int
            Document's security level
        self.description : str
            Document's description
        self.accesses : list[str]
            List of users who accessed the document and the type of access 
        self.grants : list[str]
            List of users who have been granted access to the document
    """
    
    def __init__(self, name, manager, level, description):
        """
        init: name[str] x manager[str] x level[int] x description[str] -> .
        Description: Constructor of the Document class that receives 
                     as parameters the document's name, manager, security 
                     level and description.
        """
        self.doc_name = name
        self.doc_manager = manager
        self.security_level = level
        self.description = description
        self.accesses = []
        self.grants = []
        
    def get_name(self):
        """
        get_name: . -> str
        Description: Returns the document's name.
        """
        return self.doc_name
        
    def get_security_level_int(self):
        """
        get_security_level_int: . -> int 
        Description: Returns the number related to the document's 
                     security level.
        """
        return self.security_level
        
    def get_security_level(self):
        """
        get_security_level: . -> str
        Description: Returns the document's security level.
        """
        LEVELS = ("official", "confidential", "secret", "topsecret")
        return LEVELS[self.security_level]
    
    def get_manager(self):
        """
        get_manager: . -> str
        Description: Returns the document's manager.
        """
        return self.doc_manager
    
    def get_description(self, username): 
        """
        get_description: str -> str
        Description: Returns the document's description and adds to the list
                     of accesses a tuple which consists of the username of the
                     user who updated the document and the type of access made.
                     
        """
        self.accesses.append((username, "[read]"))
        return self.description
        
    def set_description(self, username, description):
        """
        set_description: str x str -> .
        Description: Updates the document's description and adds to the list
                     of accesses a tuple which consists of the username of the
                     user who read the document and the type of access made.
        """
        self.description = description
        self.accesses.append((username, "[write]"))
        
    def grant(self, username):
        """
        grant: str -> .
        Description: Adds the username to the list of users who have been 
                     granted access to the document. 

        """
        self.grants.append(username)
        
    def number_accesses(self):
        """
        number_acesses: . -> int
        Description: Returns the number of times a document was updated or 
                     read.
        """
        return len(self.accesses)
    
    def number_grants(self):
        """
        number_grants: . -> int
        Description: Returns the number of users who have been granted access
                     to the document.
        """
        return len(self.grants)
    
    def msg_accesses(self):
        """
        msg_acesses: . -> str
        Description: Returns a message that contains information about 
                     the users who have updated or read the document as well
                     as the type of access.
        """
        message = ""
        for a in self.accesses:
            msg = a[0] + " " + a[1]
            if message == "":
                message = message + msg
            else:
                message = message + ", " + msg
        return message
    
    def msg_grants(self):
        """
        msg_grants: . -> str
        Description: Returns a message that contains information about 
                     the users who have been granted access to the document.
        """
        message = ""
        for g in self.grants:
            if message == "":
                message = message + g
            else:
                message = message + ", " + g
        return message