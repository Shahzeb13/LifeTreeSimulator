from asyncio import Server
from person import Person


def main():

        ServerKhan = Person("Server Khan" , 100);
        ShahidRaza = Person("Shahid Raza" , 60);
        KhalidRaza = Person("Khalid Raza" , 70);
        RashidFaheem = Person("Rashid Faheem" , 30);
        Shahzeb = Person("Shahzeb" , 22);
        Ibrahim = Person("Ibrahim" , 16);
        Marukh = Person("Marukh Rashid" , 13);
        Mehrish = Person("Mehrish Rashid" , 10);
        Saad = Person("Saad Rashid" , 7);
        Mashoom = Person("Mashoom Rashid" , 2);

        ServerKhan.add_child(ShahidRaza);
        ServerKhan.add_child(KhalidRaza);
        KhalidRaza.add_child(RashidFaheem);
        ShahidRaza.add_child(Shahzeb);
        ShahidRaza.add_child(Ibrahim);
        RashidFaheem.add_child(Marukh);
        RashidFaheem.add_child(Mehrish);
        RashidFaheem.add_child(Saad);
        RashidFaheem.add_child(Mashoom);
        # RashidFaheem.add_child("ali");

        ServerKhan.family_tree();

        # print(ServerKhan.name); # i cannot access it 
        # print(ServerKhan.getName()); #no encupsulation

        # print("ServerKhan.age") # cab't access this either
        # print(ServerKhan.getAge());
        # ServerKhan.find_decendents();
        # for child in ServerKhan.children:
        #         print(child.__dict__);
        # print(KhalidRaza.find_decendents());
        
        # print(ServerKhan.search_by_name("Saad Rashid"));
        # print(ServerKhan.find_Ancestors("Saad"));


        # print(ServerKhan.search_by_age(13));

        # print(ServerKhan.find_Ancestors("Saad Rashid"));


        # print(ServerKhan.CountnTotalMemebersInTree());
        print(ServerKhan.findTreeDepth());
if __name__ == "__main__":
    main()