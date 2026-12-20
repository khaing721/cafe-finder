from flask import Flask, render_template, request, abort

from datetime import date

app = Flask(__name__)

# Sample cafe information
cafes = [
    {
        "name": "Green Leaf Cafe",
        "location": "Hongdae",
        "station": "Hongik University",
        "description": "A cozy place to enjoy coffee."
    },
    {
        "name": "Morning Coffee",
        "location": "Gangnam",
        "station": "Gangnam",
        "description": "Perfect for coffee and desserts."
    },
    {
        "name": "Cozy Corner",
        "location": "Seongsu",
        "station": "Seongsu",
        "description": "A peaceful cafe for relaxing."
    },
    {
        "name": "Coffee Garden",
        "location": "Konkuk University",
        "station": "Konkuk University",
        "description": "A lovely cafe near the university."
    },
    {
        "name": "Sweet Bean",
        "location": "Sinchon",
        "station": "Sinchon",
        "description": "Delicious drinks and desserts."
    }
]   # Example cafe menus (fictional data)

menus = {
    "Green Leaf Cafe": [
        {"name": "Americano", "price": 4500},
        {"name": "Cafe Latte", "price": 5000},
        {"name": "Matcha Latte", "price": 5500},
        {"name": "Cheesecake", "price": 6500}
    ],

    "Morning Coffee": [
        {"name": "Americano", "price": 4000},
        {"name": "Cappuccino", "price": 5000},
        {"name": "Croissant", "price": 4500},
        {"name": "Chocolate Cake", "price": 6000}
    ],

    "Cozy Corner": [
        {"name": "Vanilla Latte", "price": 5500},
        {"name": "Cold Brew", "price": 5000},
        {"name": "Strawberry Cake", "price": 6500}
    ],

    "Coffee Garden": [
        {"name": "Americano", "price": 4000},
        {"name": "Caramel Macchiato", "price": 5500},
        {"name": "Bagel", "price": 4500}
    ],

    "Sweet Bean": [
        {"name": "Cafe Latte", "price": 5000},
        {"name": "Milk Tea", "price": 5500},
        {"name": "Tiramisu", "price": 6500}
    ]
}


@app.route("/")
def home():

    search_type = request.args.get("search_type", "name")
    query = request.args.get("query", "").strip().lower()

    if search_type not in ("name", "location", "station"):
        search_type = "name"

    filtered_cafes = cafes

    if query:
        filtered_cafes = [
            cafe for cafe in cafes
            if query in cafe[search_type].lower()
        ]

    cafe_results = [
        {
            **cafe,
            "id": cafes.index(cafe)
        }
        for cafe in filtered_cafes
    ]

    return render_template(
        "index.html",
        cafes=cafe_results,
        query=query,
        search_type=search_type
    )

@app.route("/cafe/<int:cafe_id>")
def cafe_detail(cafe_id):

    if cafe_id < 0 or cafe_id >= len(cafes):
        abort(404)

    cafe = cafes[cafe_id]

    cafe_menu = menus.get(cafe["name"], [])

    return render_template(
        "detail.html",
        cafe=cafe,
        menu=cafe_menu,
        cafe_id=cafe_id
    )


@app.route("/book/<int:cafe_id>", methods=["GET", "POST"])
def book_cafe(cafe_id):
    if cafe_id < 0 or cafe_id >= len(cafes):
        abort(404)

    cafe = cafes[cafe_id]
    today = date.today().isoformat()
    error = None

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        booking_date = request.form.get("date", "")
        booking_time = request.form.get("time", "")
        guests_text = request.form.get("guests", "")

        try:
            selected_date = date.fromisoformat(booking_date)
            guests = int(guests_text)

            time_parts = booking_time.split(":")

            valid_time = (
                len(time_parts) == 2
                and all(part.isdigit() for part in time_parts)
                and 0 <= int(time_parts[0]) <= 23
                and 0 <= int(time_parts[1]) <= 59
            )

            if not name or len(name) > 60:
                error = "Please enter a valid name."

            elif selected_date < date.today():
                error = "Please choose today or a future date."

            elif not valid_time:
                error = "Please enter a valid time."

            elif guests < 1 or guests > 6:
                error = "Please select 1 to 6 guests."

        except (ValueError, TypeError):
            error = "Please complete all fields correctly."

        if error is None:
            return render_template(
                "confirmation.html",
                cafe=cafe,
                name=name,
                booking_date=booking_date,
                booking_time=booking_time,
                guests=guests
            )

    return render_template(
        "booking.html",
        cafe=cafe,
        cafe_id=cafe_id,
        today=today,
        error=error
    )
if __name__ == "__main__":
    app.run()