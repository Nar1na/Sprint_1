TYPES = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

TICKETS = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}


def drop_duplicated_tickets(tickets):
    first_key_value, *rest = tickets.items()
    ticket_set = set(first_key_value[1])
    for key, values in tickets.items():
        if key == first_key_value[0]:
            continue
        new_tickets_list = []
        for value in values:
            if value not in ticket_set:
                new_tickets_list.append(value)
                ticket_set.add(value)
        tickets[key] = new_tickets_list
    print(tickets)
    return tickets

def map_types_with_tickets(types, tickets):
    tickets = drop_duplicated_tickets(tickets)
    mapped_types = {}
    for key, value in tickets.items():
        mapped_types[types[key]] = value
    print(mapped_types)

map_types_with_tickets(TYPES, TICKETS)
