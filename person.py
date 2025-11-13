class Person:
    
    def __init__(self, name , age):
        self.__name = name;
        self.__age = age;
        self.__children = [];


    def getName(self):
        return self.__name;

    def getAge(self):
        return self.__age;

    def setAge(self , age):
        if age < 0:
            return ValueError("Age Cannot be Negative");
        self.__age = age;

    def add_child(self , child):
        if isinstance(child , Person):
            self.__children.append(child);
        else: 
            return ValueError("Child must be a person Object");




    def family_tree(self, level=0):
        print("   " * level + f"|-- {self.__name} ({self.__age})");
        for child in self.__children:
            child.family_tree(level + 1);


    def search_by_name(self, target_name):
        if self.__name == target_name:
            return self.__dict__;
        for child in self.__children:
           found =  child.search_by_name(target_name);
           if found:
            return found;
        return None;


            
    def search_by_age(self, target_age):
        if self.__age == target_age:
            return self.__dict__;
        for child in self.__children:
            found = child.search_by_age(target_age);
            if found:
                return found;
        return None;



    '''
        John
    ├─ Anna
    │   └─ Ella
    └─ Alex



    '''

    def find_decendents(self):#self = Khalid Raza 
        #Manual Stack Implementation 
        # decendants  = [];
        # # for child in decendants:
        # stack = [self];

        # while stack: 
        #     current = stack.pop();
        #     for child in current.__children:
        #         decendants.append(child.__name);
        #         stack.append(child);
        # return decendants;

        #Recursion
        decendants = [];
        for child in self.__children:
            decendants.append(child);
            child_descendants = child.find_decendents()  # Get child's descendants
            for name in child_descendants:
                decendants.append(name)
        return decendants;

        
      
    '''
        John
    ├─ Anna
    │   └─ Ella
    └─ Alex



    '''

    def find_Ancestors(self , target_name):
        
        path = [];
        path.append(self.__name);
        if self.__name == target_name:
            return []; 
        
        for child in self.__children:
            result = child.find_Ancestors(target_name); 
            if result is not None:
                return path + result;
        return None;
                          


    '''
    Recursion:
    Frame 1:
    node = John 
    path = ['John'];
    Children = [Anna , Ella]
    target_name = Ella
    Frame 1 is freezed on first children recursive call

    Frame2 :
    node = Anna
    path = ["Anna"];
    children = [Ella]
    target-Name = Ella
    frame 2 freezes on first children recursive call

    Frame 3:
    node  = Ella
    path = ["Ella"];
    children = []
    target_name = Ella
    node ella has no further nodes so it returns Path ["Ella"] to the 
    





    '''




    '''

        A
      / | \
     B  C  D
       / \
      E   F


    '''

    def CountnTotalMemebersInTree(self):
        if self is None:
            return 0;
        
        total  = 1;
        for child in self.__children:
            total += child.CountnTotalMemebersInTree();

        return total;



        '''
         frame 1:
         node = A
         total  = 1;
        after B return to A ,total becomes 2
        After C return to A , total bcomes 3
        after D retrn to A , total becomes 4
         frame 2 : 
         Node = B
         total  = 1

         frame 3:
         Node c:
         total = 1;
         return total  1 to  node A


              
        





        '''



        
        '''

          A
        / | \
       B  C  D
         / \
        E   F



    [[A , B] , [A,C] , [A , D] , [A ,C , E] , [A , C , F]]
        '''
    def findTreeDepth(self):
        paths = [];
        

        def dfs(node,  path):
            # path = path;
            
            # path = [];
            path.append(node.__name);
            
            
            for child in node.__children:
                dfs(child , path);
                # path = path + result;
                # paths.append(path);
            if not node.__children:
                paths.append(path.copy());     
            path.pop();  

            # return path;
            # for child in result:
            #     for child in path:
            #         # if i use loop to merge the [A] and [B] that is not
            #         #good becasue for this will add every single child to every
            #         #single child in path
        dfs(self , []);
        return paths;
                    
        # how can i merge [[A]] and [[B]] [A] and [B]
             
        

        '''
        Frame1:
         path  =  [[A]];
        Frame 2: 
         path = [[B]]



        '''
        




    '''i can create a list where i can save each 
    path and then return the largest value from that
    list!


    


    '''


