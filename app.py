from pyexpat import features
from flask import Flask, render_template, request

app=Flask(__name__)

def prediction_price(featurelist):
    filename='model/predictor.pickle'
    with open (filename, 'rb') as f: #rb means read binary
        import pickle
        model=pickle.load(f)
        predvalue=model.predict([featurelist]) #model needs 2D array
        return predvalue

@app.route('/', methods=['GET', 'POST'])
def hello():
    pred=0 #if we dont submit the form then pred=0
    # Default values for first load
    ram = weight = company = typename = os = cpu = gpu = ''
    touchscreen = ips = False
    feature_list = None
    if request.method == 'POST':
        ram = request.form.get('ram')
        #print ("ram:", ram)
        weight = request.form.get('weight') #name="weight" in html
        company = request.form.get('company')
        print(company)
        typename = request.form.get('typename')
        os = request.form.get('os')
        cpu = request.form.get('cpu')
        gpu = request.form.get('gpu')
        touchscreen = request.form.get('touchscreen')
        ips = request.form.get('ips')

        print(f"Received data: ram={ram}, weight={weight}, company={company}, typename={typename}, os={os}, cpu={cpu}, gpu={gpu}, touchscreen={touchscreen}, ips={ips}")
        feature_list=[int(ram), float(weight), 1 if touchscreen else 0, 1 if ips else 0] 
        print("Feature list:", feature_list)
        #len means if it is checked then 1 else 0

        #Using append() for one-hot encoded features
        company_list=['Acer', 'Apple','Asus', 'Dell', 'HP', 'Lenovo','MSI', 'Other', 'Toshiba']
        # for item in company_list:
        #     if item==company:
        #         feature_list.append(1)
        #     else:
        #         feature_list.append(0)

        typename_list=['2 in 1 Convertible', 'Gaming', 'Netbook', 'Notebook', 'Ultrabook', 'Workstation']
        os_list=['Linux', 'Mac', 'Other', 'Windows']
        cpu_list=['AMD', 'Intel Core i3', 'Intel Core i5','Intel Core i7', 'Other']
        gpu_list=['AMD', 'Intel', 'Nvidia']   

        def transeverse(list, value):
            for item in list:
                if item==value:
                    feature_list.append(1)
                else:
                    feature_list.append(0)

        transeverse(company_list, company)
        transeverse(typename_list, typename)
        transeverse(os_list, os)
        transeverse(cpu_list, cpu)
        transeverse(gpu_list, gpu)

        print(feature_list)

        pred= prediction_price(feature_list) 
        print(f"Predicted price: {pred}")
        pred = float(pred[0])          # remove array brackets
        pred = pred * 362.64           # convert EUR → LKR
        pred = f"{pred:,.2f}"          # format with commas + 2 decimals

    return render_template('index.html', pred=pred,ram=ram, weight=weight, company=company, typename=typename, os=os, cpu=cpu, gpu=gpu, touchscreen=touchscreen, ips=ips)
     # not only pred but also other variables are sent to html to retain the submitted values in form
if __name__ == '__main__':
    app.run(debug=True)