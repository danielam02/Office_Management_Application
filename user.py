# -*- coding: utf-8 -*-
"""
Created on 4/12/2020 - 15/1/2021

@authors: Daniela Marques, 59939, MIEF
          Gonçalo Marujo, 60101, MIEF
          Iara Gonçalves, 60259, MIEF
"""

class User:
    
    """
    Class that represents a user.
    
    Attributes:
        self.user_id : str
            User's identification
        self.security_level : int
            User's security level
        self.access_documents : list[Document]
            List of documents that the user has access to
        self.managing_documents : list[Document]
            List of documents managed by the user     
    """
    
    def __init__(self, name, level):
        """
        init: name[str] x level[int] -> .
        Description: Constructor of the User class that receives as parameters 
                     the user's name and security level.       
        """
        self.user_id = name
        self.security_level = level
        self.access_documents = []
        self.managing_documents = []
    
    def get_name(self):
        """
        get_name: . -> str
        Description: Returns the user´s name.
        """
        return self.user_id
          
    def get_security_level_int(self):
        """
        get_security_level_int: . -> int
        Description: Returns the number related to the user's security level.
        """
        return self.security_level
        
    def get_security_level(self):
        """
        get_security_level: . -> str
        Description: Returns the user's security level.
        """
        LEVELS = ("official", "confidential", "secret", "topsecret")
        return LEVELS[self.security_level]
    
    def get_access_documents(self):
        """
        get_access_documents: . -> list[Document]
        Description: Returns the list of documents that the user has access to.
        """
        return self.access_documents
    
    def get_managing_documents(self):
        """
        get_managing_documents: . -> list[Document]
        Description: Returns the list of documents managed by the user.
        """
        return self.managing_documents
    
    def number_managing_documents(self):
        """
        number_get_managing_documents: . -> int
        Description: Returns the number of documents managed by the user.
        """
        return len(self.managing_documents)
    
    def number_grants_given(self):
        """
        number_grants_given: . -> int
        Description: Returns the number of grants given by the user.
        """
        i = 0
        for d in self.managing_documents:
            i = i + d.number_grants()
        return i
    
    def add_access_document(self, doc):
        """
        add_acess_document: Document -> .
        Description: Adds a document to the list of documents that the 
                     user has access to.
        """
        self.access_documents.append(doc)
        
    def add_managing_document(self, doc):
        """
        add_managing_document: Document -> .
        Description: Adds a document to the list of documents managed 
                     by the user.
        """
        self.managing_documents.append(doc)
        
    def which_managing_document(self, docname):
        """
        which_managing_document: str -> Document
        Description: Searches a document by its name in the list of documents 
                     managed by the user and returns it.
        """
        for d in self.managing_documents:
            if d.get_name() == docname:
                return d
          