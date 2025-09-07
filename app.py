from flask import Flask,render_template,request, jsonify
app= Flask(__name__)
@app.route('/',methods=['GET','POST'])
def home_page():
    return render_template('index.html')
@app.route('/math',methods=['POST'])
def math_operation():
    ops = request.form['operation']
    num1 = int(request.form['num1'])
    num2 = int(request.form['num2'])
    
    if ops == 'add':
        result_val = num1 + num2
        result = f'The sum of {num1} and {num2} is {result_val}'
    elif ops == 'subtract': 
        result_val = num1 - num2
        result = f'The difference of {num1} and {num2} is {result_val}'
    elif ops == 'multiply':
        result_val = num1 * num2
        result = f'The product of {num1} and {num2} is {result_val}'
    elif ops == 'divide':
        if num2 != 0:
            result_val = num1 / num2
            result = f'The division of {num1} by {num2} is {result_val}'
        else:
            result = "Error: Division by zero"
    else:
        result = "Invalid operation"
        
    return render_template('results.html', result=result)

@app.route('/postman_data',methods=['POST'])
def math_operation_api():
    if request.is_json:
        ops = request.json['operation']
        num1 = int(request.json['num1'])
        num2 = int(request.json['num2'])
        
        if ops == 'add':
            result_val = num1 + num2
            result = f'The sum of {num1} and {num2} is {result_val}'
        elif ops == 'subtract': 
            result_val = num1 - num2
            result = f'The difference of {num1} and {num2} is {result_val}'
        elif ops == 'multiply':
            result_val = num1 * num2
            result = f'The product of {num1} and {num2} is {result_val}'
        elif ops == 'divide':
            if num2 != 0:
                result_val = num1 / num2
                result = f'The division of {num1} by {num2} is {result_val}'
            else:
                result = "Error: Division by zero"
        else:
            result = "Invalid operation"
            
        return jsonify({'result': result})
    else:
        return jsonify({"error": "Request must be JSON"}), 400

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)