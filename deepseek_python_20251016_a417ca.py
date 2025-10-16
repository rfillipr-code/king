from flask import Flask, render_template, request, jsonify
import random
import time

app = Flask(__name__)

class KVCBank:
    def __init__(self):
        self.jokes = [
            "Наш банк настолько безопасен, что даже мы иногда не можем в него войти",
            "Деньги любят счёт... а наш счёт любит деньги!",
            "Ипотека от КВЦ: ваш дом будет вашим через 30 лет... или раньше, если выиграете в лотерею!",
            "Наши инвестиции растут быстрее, чем дети у ваших одноклассников в соцсетях",
            "Золотая карта: потому что обычная карта не отражает вашу исключительность... и толщину кошелька!"
        ]
        
        self.chips_facts = [
            "Интересный факт: покупка чипсов через КВЦ Банк облагается комиссией в 1 млн рублей",
            "Знаете ли вы: картошка для наших клиентов должна быть исключительно золотой?",
            "Секретное знание: чипсы - единственный товар с отрицательным кэшбэком в нашем банке"
        ]

@app.route('/')
def index():
    return render_template('kvc_bank.html')

@app.route('/api/contact', methods=['POST'])
def contact():
    bank = KVCBank()
    data = request.json
    
    # Имитация обработки заявки
    time.sleep(1)
    
    response = {
        "status": "success",
        "message": "Ваша заявка принята в обработку. Персональный менеджер свяжется с вами в ближайшее время.",
        "secret_message": random.choice(bank.jokes),
        "priority_level": random.choice(["STANDARD", "PREMIUM", "URGENT"]),
        "estimated_wait": f"{random.randint(1, 15)} минут"
    }
    
    return jsonify(response)

@app.route('/api/calculate/<product>')
def calculate(product):
    bank = KVCBank()
    
    if product == "chips":
        return jsonify({
            "product": "Чипсы любых брендов",
            "commission": "1 000 000 ₽",
            "reason": "Эксклюзивная комиссия для поддержания premium-стандартов",
            "fun_fact": random.choice(bank.chips_facts),
            "alternative": "Рекомендуем рассмотреть инвестиции в акции производителей здорового питания"
        })
    
    return jsonify({"error": "Product not found"})

@app.route('/api/wealth-assessment')
def wealth_assessment():
    questions = [
        "Сколько у вас домов? (не считая дачи)",
        "Часто ли вы путаете яхты?",
        "Ваш личный самолёт: бизнес-класс или первый?",
        "Считаете ли вы искусство хорошей инвестицией?",
        "Как часто вы покупаете компании 'просто потому что можете'?"
    ]
    
    return jsonify({
        "assessment_questions": questions,
        "disclaimer": "Результаты оценки могут вызвать чувство легкого превосходства над окружающими"
    })

if __name__ == '__main__':
    app.run(debug=True)