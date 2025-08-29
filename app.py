from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/bfhl', methods=['POST'])
def process_data():
    try:
        data = request.get_json()
        if not data or 'data' not in data:
            raise ValueError("JSON data is missing or 'data' key not found.")

        input_array = data['data']
        
        odd_numbers = []
        even_numbers = []
        alphabets = []
        special_characters = []
        all_alpha_chars = []
        total_sum = 0

        for item in input_array:
            if item.isalpha():
                alphabets.append(item.upper())
                for char in item:
                    all_alpha_chars.append(char)
            elif item.replace('.', '', 1).isdigit() or (item.startswith('-') and item[1:].replace('.', '', 1).isdigit()):
                try:
                    num = int(item)
                    if num % 2 == 0:
                        even_numbers.append(str(num))
                    else:
                        odd_numbers.append(str(num))
                    total_sum += num
                except ValueError:
                    special_characters.append(item)
            else:
                special_characters.append(item)

        all_alpha_chars.reverse()
        concat_list = []
        for i, char in enumerate(all_alpha_chars):
            if i % 2 == 0:
                concat_list.append(char.upper())
            else:
                concat_list.append(char.lower())
        concat_string = "".join(concat_list)


        response = {
            "is_success": True,
            "user_id": "anuj04092005",
            "email": "Yanuj@example.com",
            "roll_number": "1234567",
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(total_sum),
            "concat_string": concat_string
        }
        
        return jsonify(response), 200

    except Exception as e:
        return jsonify({
            "is_success": False,
            "error_message": str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True)