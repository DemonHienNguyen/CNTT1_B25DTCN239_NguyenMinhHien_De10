raw_tickets: list[dict[str, str | int]] = [
{"ticket_id": "TCK001", "movie": "Avengers: Endgame", "price": 120000, "seat": "A12", "status":
"booked"},
{"ticket_id": " tck002 ", "movie": "Spider-man: No Way Home", "price": 150000, "seat": "B05", "status":
"available"},
{"ticket_id": "TCK003", "movie": "The Batman", "price": 130000, "seat": "C08", "status": "booked"},
{"ticket_id": "TCK004", "movie": "Superman: Legacy", "price": 140000, "seat": "D10", "status":
"cancelled"},
{"ticket_id": "TCK005", "movie": "Ironman: Rise of Technovore", "price": 160000, "seat": "E15", "status":
"booked"}
]


def clean_and_validate_tickets(the_list_to_clean: list[dict[str, str | int]]):
    for index, ticket in enumerate(the_list_to_clean):
        ticket["ticket_id"] = str(ticket["ticket_id"]).strip().upper()
        if str(the_list_to_clean[index]["ticket_id"]).startswith("TCK") and len(str(the_list_to_clean[index]["ticket_id"])[2:]) == 3 and str(the_list_to_clean[index]["ticket_id"])[2:].isdigit():
            the_list_to_clean.pop(index)

def search_tickets(the_list: list[dict[str, str | int]], the_price: int, status_search: str):
    if status_search == "":
        sort_list = the_list
    else: 
        sort_list  = [item for item in the_list if item["status"] == status_search]
    
    return [tick for tick in sort_list if int(tick["price"]) <= the_price]


def sort_tickets_by_price_asc(the_list: list[dict[str, str| int]]):
    for i in range(0, len(the_list) -1,1):
        for j in range(i, len(the_list) - i - 1, 1):
            if int(the_list[j]["price"]) > int(the_list[j+1]["price"]):
                the_list[j], the_list[j+1] = the_list[j+1], the_list[j]

if __name__ == "__main__":
    clean_and_validate_tickets(raw_tickets)
    print("Danh sách sau khi được làm sạch: ")
    for tick in raw_tickets:
        print(tick)
    
    the_status = input("Nhập trạng thái mà bạn muốn tìm: ").strip().lower()
    the_price = int(input("Nhập giá của vé đó: "))
    result = search_tickets(raw_tickets,the_price=the_price, status_search = the_status)
    print("Danh sách được lọc:")
    for item in result:
        print(item)
    sort_tickets_by_price_asc(raw_tickets)
    print("Danh sách sau khi được sắp xếp: ")
    for item in raw_tickets:
        print(item)
        