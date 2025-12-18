from linked_list import LinkedList

ll = LinkedList()
ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_beginning(5)
ll.display()

ll.reverse()
ll.display()

print("Middle:", ll.find_middle())
print("Search 20:", ll.search(20))
