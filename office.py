# -*- coding: utf-8 -*-
"""
Created on 4/12/2020 - 15/1/2021

@authors: Daniela Marques, 59939, MIEF
          Gonçalo Marujo, 60101, MIEF
          Iara Gonçalves, 60259, MIEF
"""

from user import User
from document import Document

class Office:
    
    """
    Class that represents the interaction between the users and the documents.
    
    Attributes:
        self.users : dict [str, User]
            Users collection
        self.documents : list [Document]
            Documents collection
    """ 
    
    def __init__(self):
        """
        Description: Class Office constructor.
        """
        self.users = {}
        self.documents = []
        
# User's related methods

    def add_user(self, username, security_level):
        """
        add_user: str x int -> .
        Description: Creates a User type object.
                     Adds the user to the Users collection.
                     Adds to the user's access documents list all the documents
                     in the documents collection to which it has access to.
        """
        user = User(username, security_level)
        self.users[username] = user
        for d in self.documents:
            if d.get_security_level_int() <= user.get_security_level_int():
                user.add_access_document(d)
        
    def user_exists(self, username):
        """
        user_exists: str -> Bool
        Description: Determines whether the user exists or not.
        """
        return username in self.users.keys()
        
    def list_users(self):
        """
        list_users: . -> list[User]
        Description: Returns all the registered users.
        """
        list_all = []
        for username in sorted(self.users.keys(), key=str.lower):
            list_all.append(self.users[username])
        return list_all
    
    def number_users(self):
        """
        number_users: . -> int
        Description: Returns the number of registered users.
        """
        return len(self.users.keys())
    
    def lower_security_level(self, username, level):
        """
        lower_security_level: str x int -> Bool
        Description: Compares the user's security level with another given
                     security level.
        """
        return self.users[username].get_security_level_int() < level
    
    def manages_documents(self, username):
        """
        manages_documents: str -> Bool
        Description: Determines whether the user manages documents or not.
        """
        return len(self.users[username].get_managing_documents()) != 0
    
    def user_has_access(self, username, manager, docname):
        """
        user_has_access: str x str x str -> Bool
        Description: Determines whether the user has access to the given 
                     document or not.
        """
        doc = self.users[manager].which_managing_document(docname)
        return doc in self.users[username].get_access_documents()
    
    def managing_documents_sorted_by_level(self, username):
        """
        managing_documents_sorted_by_level: str -> list[Document]
        Description: Returns the list of documents managed by the user sorted 
                     by their security level (documents with the same security 
                     level are sorted by alphabetical order).
        """
        docs = self.users[username].get_managing_documents()
        docs_dict = {}
        for d in docs:
            docs_dict[d.get_name()] = d
        
        maxlevel = 0
        for d in docs:
            if d.get_security_level_int() > maxlevel:
                maxlevel = d.get_security_level_int()
            
        sorted_docs = []
        while len(sorted_docs) < len(docs):
            for docname in sorted(docs_dict.keys(), key=str.lower):
                if docs_dict[docname].get_security_level_int() == maxlevel:
                    sorted_docs.append(docs_dict[docname])
            maxlevel = maxlevel - 1
                    
        return sorted_docs
    
    def top_granters(self):
        """
        top_granters: . -> list[User]
        Description: Returns the list of the top 10 users with more grants 
                     given to lower security users.
        """
        maxg = 0
        granters = {}
        for u in self.users.values():
            if u.number_grants_given() > maxg:
                maxg = u.number_grants_given()
            if u.number_grants_given() != 0:
                granters[u.get_name()] = u     
                
        top_10_granters = []
        i = len(granters)
        while len(top_10_granters) < i and len(top_10_granters) < 10:
            for username in sorted(granters.keys(), key=str.lower):
                if granters[username].number_grants_given() == maxg and len(top_10_granters) < 10:
                    top_10_granters.append(granters[username])
            maxg = maxg - 1
        
        return top_10_granters
                    
# Document's related methods
        
    def add_document(self, docname, manager, security_level, description):
        """
        add_document: str x str x int x str -> .
        Description: Creates a Document type object.
                     Adds the document to the documents collection.
                     Adds the document to the list of documents managed by 
                     the user.
                     Adds the document to the access documents list of the 
                     users who have the same or higher security level than the
                     document. 
        """
        
        doc = Document(docname, manager, security_level, description)
        self.documents.append(doc)
        self.users[manager].add_managing_document(doc)
        for u in self.users.values():
            if doc.get_security_level_int() <= u.get_security_level_int():
                u.add_access_document(doc)
                
    def doc_exists_manager_account(self, docname, manager):
        """
        doc_exists_manager_account: str x str -> Bool
        Description: Determines whether the document exists in the user
                     account or not.
        """
        user = self.users[manager]
        exists = False
        for d in user.get_managing_documents():
            if d.get_name() == docname:
                exists = True
        return exists
    
    def write_document(self, docname, username, manager, description):
        """
        write_document: str x str x str x str -> .
        Description: Updates the document's description.
        """
        doc = self.users[manager].which_managing_document(docname)
        doc.set_description(username, description)
                
    def read_document(self, docname, username, manager):
        """
        read_document: str x str x str -> str
        Description: Returns the document's description.
        """
        doc = self.users[manager].which_managing_document(docname)
        return doc.get_description(username)
        
    def grant(self, username, manager, docname):
        """
        grant: str x str x str -> .
        Description: Adds the document to the user access documents list and
                     the documents´ list keeping track of the grants given.
        """
        doc = self.users[manager].which_managing_document(docname)
        self.users[username].add_access_document(doc)
        doc.grant(username)
        
    def top_leaked(self): 
        """
        top_leaked: . -> List[Document]
        Description: Returns the list of the top 10 documents that were 
                     “leaked”.
        """
        leaked_docs = {}
        for d in self.documents:
            if d.number_grants() != 0:
                leaked_docs[d.get_name()] = d
                
        maxg = 0
        for d in leaked_docs.values():
            if d.number_grants() > maxg:
                maxg = d.number_grants()
        
        top_10_leaked = []
        i = len(leaked_docs.keys())
        while len(top_10_leaked) < i and len(top_10_leaked) < 10:
            for docname in sorted(leaked_docs.keys(), key=str.lower):
                if leaked_docs[docname].number_grants() == maxg and len(top_10_leaked) < 10:
                    top_10_leaked.append(leaked_docs[docname])
            maxg = maxg - 1
        
        return top_10_leaked