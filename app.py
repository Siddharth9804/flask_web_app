from flask import Flask, render_template, request, redirect

app = Flask(__name__)

FILE_NAME = "data.txt"

# Read data from file
def read_data():
    try:
        with open(FILE_NAME, "r") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        return []

# Write data to file
def write_data(items):
    with open(FILE_NAME, "w") as f:
        for item in items:
            f.write(item + "\n")

# Home page (GET + POST)
@app.route("/", methods=["GET", "POST"])
def index():
    items = read_data()

    if request.method == "POST":
        new_item = request.form.get("item")
        if new_item:
            items.append(new_item)
            write_data(items)
        return redirect("/")

    return render_template("index.html", items=items)

# Delete item
@app.route("/delete/<int:index>")
def delete(index):
    items = read_data()
    if index < len(items):
        items.pop(index)
        write_data(items)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)