events=[]
def add_event():
    title=input('Event title: ').strip(); date=input('Event date: ').strip()
    if title and date: events.append({'title':title,'date':date}); print('Event added.')
    else: print('Both fields are required.')
def register():
    if not events: print('No events available.'); return
    for i,e in enumerate(events,1): print(i,e['title'],'-',e['date'])
    try: idx=int(input('Event number: '))-1; name=input('Student name: ').strip(); events[idx].setdefault('students',[]).append(name); print('Registration saved.')
    except (ValueError,IndexError): print('Invalid selection.')
def view():
    for e in events: print(e['title'],e['date'],'Registrations:',', '.join(e.get('students',[])) or 'None')
while True:
    print('\\n1 Add event  2 Register  3 View  4 Exit'); c=input('Choice: ')
    if c=='1': add_event()
    elif c=='2': register()
    elif c=='3': view()
    elif c=='4': break
    else: print('Invalid choice.')