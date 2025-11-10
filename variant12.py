


def calculate_price_per_ticket(events):
    prices = []

    for i in events:
        prices.append((i[0],i[3]/i[2]))
    return prices



def find_top_earning_event(events):
    id_revenue = []
    for i in events:
        id_revenue.append((i[0],i[3]))
    id_revenue.sort()
    highest = 0
    highest_event = ''
    for i in id_revenue:
        if i[1] >= highest:
            highest = i[1]
            highest_event = i[0]
    return [highest_event, highest]
    


def get_events_by_artist(events, artist_name):
    ids = []
    for i in events:
        if artist_name in i:
            ids.append(i[0])
    return  ids



def get_artist_sales_summary(events):
    artists = []
    tickets = []
    combined = []

    for i in events:
        if i[1] not in artists:
            artists.append(i[1])

    for i in artists:
        ticket = 0
        for j in events:
            if i in j:
                ticket += j[2]
        tickets.append(ticket)
        combined.append((i,ticket))
        ticket = 0
    combined.sort()

    return combined



def analyze_ticket_sales(events,artist):
    top_earning_event_id = find_top_earning_event(events)
    artist_events = get_events_by_artist(events,artist)
    artist_summary = get_artist_sales_summary(events)
    return (top_earning_event_id, artist_events, artist_summary)

events = [
    ('EV101', 'The Killers', 5000, 375000),       # Revenue: 375000
    ('EV205', 'Imagine Dragons', 8000, 600000),   # Revenue: 600000
    ('EV102', 'The Killers', 4500, 360000),       # Revenue: 360000
    ('EV301', 'Coldplay', 10000, 950000),         # Revenue: 950000
    ('EV206', 'Imagine Dragons', 8500, 680000)    # Revenue: 680000
]
artist = 'Imagine Dragons'

print(analyze_ticket_sales(events,artist))