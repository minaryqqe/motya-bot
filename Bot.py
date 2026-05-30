import time
import threading
import sys
import os
import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType
from vk_api.upload import VkUpload
from vk_api.utils import get_random_id
from vk_api.keyboard import VkKeyboard, VkKeyboardColor
from dotenv import load_dotenv

load_dotenv()
sys.stdout.reconfigure(line_buffering=True)

keyboard_next = VkKeyboard(one_time=True)
keyboard_next.add_button('➡️ Дальше', color=VkKeyboardColor.PRIMARY)
keyboard_next.add_button('🏠 В главное меню', color=VkKeyboardColor.SECONDARY)

keyboard_next_back = VkKeyboard(one_time=True)
keyboard_next_back.add_button('⬅️ Назад', color=VkKeyboardColor.PRIMARY)
keyboard_next_back.add_button('➡️ Дальше', color=VkKeyboardColor.PRIMARY)
keyboard_next_back.add_line()
keyboard_next_back.add_button('🏠 В главное меню', color=VkKeyboardColor.SECONDARY)

keyboard_finish = VkKeyboard(one_time=True)
keyboard_finish.add_button('⬅️ Назад', color=VkKeyboardColor.PRIMARY)
keyboard_finish.add_button('➡️ Завершить', color=VkKeyboardColor.PRIMARY)
keyboard_finish.add_line()
keyboard_finish.add_button('🏠 В главное меню', color=VkKeyboardColor.SECONDARY)

keyboard = VkKeyboard(one_time=True)
keyboard.add_button('🐈 Маршруты', color=VkKeyboardColor.SECONDARY)
keyboard.add_button('📍 Где найти Мотю?', color=VkKeyboardColor.NEGATIVE)

keyboard_back = VkKeyboard(one_time=True)
keyboard_back.add_button('🏠 В главное меню', color=VkKeyboardColor.PRIMARY)

keyboard_spb = VkKeyboard(one_time=True)
keyboard_spb.add_button('🌉 Санкт-Петербург', color=VkKeyboardColor.SECONDARY)
keyboard_spb.add_line()
keyboard_spb.add_button('🏠 В главное меню', color=VkKeyboardColor.PRIMARY)

keyboard_routes = VkKeyboard(one_time=True)
keyboard_routes.add_button('Центр Моти: коты, купола и тайные двери', color=VkKeyboardColor.SECONDARY)
keyboard_routes.add_line()
keyboard_routes.add_button('🏠 В главное меню', color=VkKeyboardColor.PRIMARY)

token = os.getenv("VK_TOKEN")
GROUP_ID = int(os.getenv("GROUP_ID"))

authorize = vk_api.VkApi(token=token)
longpoll = VkBotLongPoll(authorize, group_id=GROUP_ID)
upload = VkUpload(authorize)

step = {}

foto = {
    1: "images/point1.png",
    2: "images/point2.png",
    3: "images/point3.png",
    4: "images/point4.png",
    5: "images/point5.png",
    6: "images/point6.png",
    7: "images/point7.png"
}

photo_cache = {}


def get_photo_attachment(point_num):
    if point_num in photo_cache:
        return photo_cache[point_num]

    path = foto[point_num]

    if not os.path.exists(path):
        print(f" Файл не найден: {path}")
        return None
    if os.path.getsize(path) == 0:
        print(f" Файл пустой: {path}")
        return None

    for attempt in range(3):
        try:
            photo = upload.photo_messages(photos=path)[0]
            photo_cache[point_num] = f"photo{photo['owner_id']}_{photo['id']}"
            return photo_cache[point_num]
        except Exception as e:
            print(f" Попытка {attempt + 1} загрузки фото {point_num} не удалась: {e}")
            time.sleep(2)

    print(f" Не удалось загрузить фото {point_num}")
    return None


def preload_photos():
    print(" Предзагрузка фотографий")
    for num in foto:
        result = get_photo_attachment(num)
        if result:
            print(f" Фото {num} загружено")
        else:
            print(f" Фото {num} НЕ загружено")
        time.sleep(0.5)
    print(" Предзагрузка завершена\n")


def write_message(sender, message, kb=None):
    authorize.method(
        "messages.send",
        {
            "user_id": sender,
            "message": message,
            "random_id": get_random_id(),
            "keyboard": kb.get_keyboard() if kb else None
        }
    )


def write_message_geo(sender, message, lat, lon, kb=None, attachment=None):
    authorize.method(
        "messages.send",
        {
            "user_id": sender,
            "message": message,
            "random_id": get_random_id(),
            "lat": lat,
            "long": lon,
            "keyboard": kb.get_keyboard() if kb else None,
            "attachment": attachment
        }
    )


def point1(sender):
    step[sender] = 1
    attachment = get_photo_attachment(1)
    write_message_geo(
        sender,
        "Центр Моти: коты, купола и тайные двери\n\n"
        "Магазин Купцов Елисеевых \nНевский проспект, 56\n\n"
        "Смотри, какой красивый дом, как будто попал в фильм из детства! Это магазин купцов Елисеевых. Больше ста лет назад они торговали тут самыми разными вкусностями: винами из Франции, сырами из Швейцарии, марципаном в форме огурцов, моей любимой рыбкой и икрой. Мило, не правда ли?\n\n"
        "Домик построил архитектор Барановский в стиле модерн. Раньше здесь был не просто магазин, а целый развлекательный центр - с театром и рестораном. Как бы мне хотелось увидеть это вживую!\n\n"
        "А теперь посмотри наверх. Видишь на крыше скульптуры? Это олицетворения Промышленности, Торговли, Искусства и Науки. Видимо для создателей, эти вещи являлись важными элементами дизайна.\n\n"
        "Но самое интересное - на соседнем доме. Обойди магазин справа и посмотри на карниз дома №8 по Малой Садовой. Там сидит кот Елисей, как думаешь, мы бы смогли с ним подружиться? А напротив, на доме №3, - кошка Василиса. Она такая милашка! Говорят, если загадать желание и кинуть монетку прямо на карниз котика, твоё желание обязательно сбудется. У меня лапки, так что кидать придётся тебе. А ещё есть поверье, что эти коты - память о тех, кто спасал Ленинград после Блокады от надоедливых грызунов.\n\n"
        "😸🧩Мини-квест: «Найди на фасаде магазина сову! Елисеевы любили не только котов, но и сов - они символ мудрости. Кто найдёт - тот сегодня точно не заблудится.»",
        59.934212, 30.337724,
        kb=keyboard_next,
        attachment=attachment
    )


def point2(sender):
    step[sender] = 2
    attachment = get_photo_attachment(2)
    write_message_geo(
        sender,
        "Центр Моти: коты, купола и тайные двери\n\n"
        "Казанский собор\nКазанская площадь, 2\n\n"
        "Огромная колоннада, как в Риме, правда? Это Казанский собор. В конце 19-го века Казанский собор был одним из самых крупных храмов в России. Его построили при императоре Павле I, используя только отечественные материалы. Он очень хотел, чтобы в России появилось что-то похожее на собор Святого Петра. Однако и тут не обошлось без уникальностей. Архитектор Воронихин решил направить взгляд собора на восток, а его парадный фасад на север, к Невскому проспекту. Интересное решение, не правда ли?\n\n"
        "Внутри хранится Казанская икона Божьей Матери - говорят, она чудотворная. А ещё здесь был похоронен Кутузов, тот самый полководец, который остановил Наполеона. Видишь памятники перед собором? Кутузов и Барклай де Толли даже в наши дни стоят на охранном посту.\n\n"
        "В войну 1812 года сюда привозили трофейные знамёна и ключи от взятых городов, а из серебра, которое отбили у французов, сделали иконостас. Жаль, что при советской власти, его переплавили... В соборе даже устроили Музей истории религии и атеизма. А в блокаду на площади перед собором разбили огороды - ленинградцы сажали там капусту, ведь кушать было почти нечего… Теперь службы в соборе снова идут, и икона вернулась на место.\n\n"
        "😸🧩Мини-квест: «Поднимись на колоннаду (если не боишься высоты). Оттуда открывается вид, от которого у Моти захватывает дух.\nЕсли лень подниматься - просто посиди в сквере и посчитай голубей. Их тут целые полчища.»",
        59.934199, 30.324465,
        kb=keyboard_next_back,
        attachment=attachment
    )


def point3(sender):
    step[sender] = 3
    attachment = get_photo_attachment(3)
    write_message_geo(
        sender,
        "Центр Моти: коты, купола и тайные двери\n\n"
        "Дом компании «Зингер» (Дом Книги)\nНевский проспект, 28\n\n"
        "А вот и самый узнаваемый дом Невского. Это первый «небоскреб», построенный в Санкт-Петербурге. Стеклянный купол на нём напоминает снежный шарик. Говорят, раньше там хотели сделать обсерваторию, но передумали. Сейчас там сидят работники из ВКонтакте и смотрят на город свысока. (^･o･^)ﾉ\n\n"
        "Это здание построила американская компания «Зингер». Они делали швейные машинки, о которых мечтала каждая домохозяйка того времени. Чтобы показать свои амбиции, компания построила эту штаб-квартиру прямо в центре Петербурга. Архитектор Павел Сюзор создал настоящий шедевр модерна. На фасаде даже есть американский орлан - символ США. Найди его! А скульптуры валькирий держат веретёна - отсылка к швейному делу.\n\n"
        "После революции здание национализировали и открыли «Дом Книги». И знаешь, что ещё тут было? Цензура! На третьем этаже решали, какие книги можно читать, а какие нельзя. Целое крыло занимал Леноблгорлит — это странное название носило учреждение, которое контролировало всё: от книг до спичечных коробков. Теперь здесь всё наоборот - можно купить любую книгу и пойти с ней в кафешку на втором этаже. Я люблю там сидеть на подоконнике и смотреть на прохожих. (^˵◕ω◕˵^)\n\n"
        "😸📝Подсказка: «Внутри, на втором этаже, есть кафе с видом на Невский и Казанский собор. Моя любимая полка - с детективами про котов.»",
        59.935800, 30.325875,
        kb=keyboard_next_back,
        attachment=attachment
    )


def point4(sender):
    step[sender] = 4
    attachment = get_photo_attachment(4)
    write_message_geo(
        sender,
        "Центр Моти: коты, купола и тайные двери\n\n"
        "Шведский переулок и церковь Св. Екатерины\nШведский переулок\n\n"
        "А вот тут всегда тихо... Даже когда на Невском шум и гам, в этом переулке царит спокойствие и покой. Я люблю тут поспать! Тут всё похоже на маленький уголок Скандинавии, не находишь? ( =ω= )\n\n"
        "Это Шведский переулок. Назвали так из-за церкви Святой Екатерины, которая стоит прямо перед тобой. Её построили для шведов и финнов, которые жили в Петербурге. Представляешь, приехали люди из далёких северных стран, а тут построили храм прямо как у них дома. Думаю, их это точно поразило. В этой церкви собирались не только шведы и финны, но и немцы, норвежцы, датчане - в общем, огромная община.\n\n"
        "Справа - жёлтое здание в стиле северного модерна. Его построил архитектор Лидваль, у которого вообще-то шведские корни. Видимо он не смог устоять перед соблазном принести немного другой культуры в наш любимый город. (ฅ•ω•ฅ)\n\n"
        "😸🧩Мини-квест: «Найди на фасаде дома №3 шведский флаг. Он маленький и прячется, как настоящий северный тролль.»",
        59.938937, 30.325085,
        kb=keyboard_next_back,
        attachment=attachment
    )


def point5(sender):
    step[sender] = 5
    attachment = get_photo_attachment(5)
    write_message_geo(
        sender,
        "Центр Моти: коты, купола и тайные двери\n\n"
        "Спас на Крови\nНабережная канала Грибоедова, 2Б\n\n"
        "А вот это здание точно ни с чем не перепутаешь! Луковичные главы, пёстрая мозаика - как будто пряничный домик попал в наш Петербург. (=^∇^=)\n\n"
        "Но история у этого храма достаточно грустная. Его построили на месте, где убили императора Александра II. Бомба, террористы, кровь на набережной... Отсюда и такое интересное, но жуткое название - Спас на Крови.\n\n"
        "Александр III, сын убитого, велел построить храм именно в русском стиле, как собор Василия Блаженного. Строили его 24 года. Внутри всё в мозаике - стены, потолок и даже пол. 7000 квадратных метров! Моя шерсть дыбом встаёт от такой красоты и величия.\n\n"
        "При советской власти тут был склад, потом морг, а затем и историческая выставка, где рассказывалось о терроризме и смерти царя. Представляешь, какое издевательство? Только в 1970-х храм отреставрировали и открыли как музей.\n\n"
        "Говорят, что под крышей есть икона, на которой проступают роковые для России годы: 1917, 1941, 1953... А ещё есть легенда: когда с храма снимают леса - в стране случаются потрясения. В последний раз их сняли в 1991 году. Совпадение? Рыбка для размышлений…\n\n"
        "😸🧩Мини-квест: «Присмотрись к стене храма - там маленький крестик, он отмечает место, где убили царя. Он прямо у набережной, почти у самой воды.»",
        59.940029, 30.329079,
        kb=keyboard_next_back,
        attachment=attachment
    )


def point6(sender):
    step[sender] = 6
    attachment = get_photo_attachment(6)
    write_message_geo(
        sender,
        "Центр Моти: коты, купола и тайные двери\n\n"
        "Марсово поле\nМарсово поле (со стороны миллионной улицы)\n\n"
        "Широкое поле, много места побегать. Тут всегда ветрено, даже когда в городе штиль.\n\n"
        "Раньше это место называли Потешным лугом - тут гуляли императоры и их свита. Потом устраивали военные парады. Отсюда и пошло название - Марсово поле, в честь бога войны. (^･o･^)ﾉ\n\n"
        "Сейчас в центре поля находится Вечный огонь. Его зажгли в 1957 году в память о борцах революции, которые тут похоронены. Здесь покоится больше 180 человек. А в блокаду тут был огород! Ленинградцы сажали капусту и картофель прямо на братских могилах. Жизнь сильнее смерти, да?»\n\n"
        "Но чего мы только о грустном? Между прочим, здесь в 19 веке запускали первые в России воздушные шары, а также устраивались народные гуляния с грандиозными фейерверками. (=^ ◡ ^=)\n\n"
        "😸🧩Мини-квест: «Найди памятник Суворову. Он стоит со стороны Миллионной улицы. Полководец в древнеримских доспехах - представляешь, при жизни он был маленьким и щуплым, а тут такой герой! Это первый памятник в России человеку без шапки и короны.»",
        59.944021, 30.331316,
        kb=keyboard_next_back,
        attachment=attachment
    )


def point7(sender):
    step[sender] = 7
    attachment = get_photo_attachment(7)
    write_message_geo(
        sender,
        "Центр Моти: коты, купола и тайные двери\n\n"
        "Миллионная улица и финал у Эрмитажа\nМиллионная улица / Дворцовая площадь\n\n"
        "Это Миллионная улица. Раньше тут жили самые богатые люди Петербурга. Каждый дом тут - дворец. Идёшь и считаешь: дом князя, дом графа, дом ещё какого-нибудь важного человека с усами (почти как у меня). Сама улица появилась ещё в 18 веке и соединяла Дворцовую площадь с Марсовым полем.\n\n"
        "А теперь смотри направо. Видишь арку с золотыми буквами? За ней - Эрмитаж. Огромный исторический музей, где живут коты.\n\n"
        "Да-да, настоящие эрмитажные коты! Они там официально работают - ловят мышей и охраняют экспонаты, а зарплату платят вкусняшками. Традиция пошла ещё с 18 века, когда императрица Елизавета Петровна издала указ о ссылке кошек в Зимний дворец для борьбы с грызунами. У них даже есть свой праздник. Если повезёт - увидишь там пушистого стража порядка. ฅ(• ɪ •)ฅ\n\n"
        "А вот и Дворцовая площадь. Александровская колонна, Зимний дворец, арка Главного штаба. Колонну поставили в честь победы над Наполеоном, и она держится только под тяжестью своего веса. Поздравляю, ты дошёл до финала!» (/ =ω=)/\n\n",
        59.940977, 30.317473,
        kb=keyboard_finish,
        attachment=attachment
    )

preload_photos()

last_event_time = time.time()
TIMEOUT_SECONDS = 900  # 15 минут тишины = перезапуск

def watchdog():
    global last_event_time
    while True:
        time.sleep(60)
        silence = time.time() - last_event_time
        if silence > TIMEOUT_SECONDS:
            print(f"⏰ Тишина {int(silence)} сек — принудительный перезапуск процесса")
            os._exit(1)

threading.Thread(target=watchdog, daemon=True).start()

while True:
    try:
        print("🔄 новое LongPoll-соединение")
        longpoll = VkBotLongPoll(authorize, group_id=GROUP_ID)
        last_event_time = time.time()

        for event in longpoll.listen():
            last_event_time = time.time()
            print(f"📨 Событие: {event.type}")
            try:
                if event.type == VkBotEventType.MESSAGE_NEW:
                    message = event.obj.message
                    reseived_message = message.get('text', '')
                    sender = message.get('from_id')

                    if not reseived_message or not sender:
                        continue

                    if reseived_message == "Старт" or reseived_message == "старт" or reseived_message == "🏠 В главное меню":
                        step.pop(sender, None)

                        write_message(
                            sender,
                            "Мур!🐱 Я Мотя - кошка, которая знает города.\n\n"
                            "Хочешь, пойдём гулять вместе?\n\n"
                            "Я покажу тебе свои любимые места, расскажу истории и даже дам маленькие задания.\n"
                            "Выбирай, куда пойдём: 👇",
                            kb=keyboard
                        )

                    elif reseived_message == "📍 Где найти Мотю?":
                        write_message(
                            sender,
                            "Меня можно не только встретить на улице, но и забрать с собой \n\n"
                            "Вот места, где лежат мои сувениры: \n\n"
                            "📍Невский пр., 56 - Магазин сувениров \n"
                            "📍Малый пр., 12 - Кафе «У Моти» \n"
                            "📍Малый пр., 12 - Кафе «У Моти» \n"
                            "Заходи в гости, буду ждать!",
                            kb=keyboard_back
                        )

                    elif reseived_message == "🐈 Маршруты":
                        write_message(
                            sender,
                            "Пока у меня есть маршруты по Петербургу. Остальные города - совсем скоро!",
                            kb=keyboard_spb
                        )

                    elif reseived_message == "🌉 Санкт-Петербург":
                        write_message(
                            sender,
                            "На данном этапе доступен один маршрут. \n\n"
                            "Выбери маршрут:",
                            kb=keyboard_routes
                        )

                    elif reseived_message == "Центр Моти: коты, купола и тайные двери":
                        point1(sender)

                    elif reseived_message == "➡️ Дальше":
                        s = step.get(sender, 1)
                        if s == 1:
                            point2(sender)
                        elif s == 2:
                            point3(sender)
                        elif s == 3:
                            point4(sender)
                        elif s == 4:
                            point5(sender)
                        elif s == 5:
                            point6(sender)
                        elif s == 6:
                            point7(sender)

                    elif reseived_message == "⬅️ Назад":
                        s = step.get(sender, 1)
                        if s == 2:
                            point1(sender)
                        elif s == 3:
                            point2(sender)
                        elif s == 4:
                            point3(sender)
                        elif s == 5:
                            point4(sender)
                        elif s == 6:
                            point5(sender)
                        elif s == 7:
                            point6(sender)
                        else:
                            point1(sender)

                    elif reseived_message == "➡️ Завершить":
                        write_message(
                            sender,
                            "Ура! Ты прошёл весь мой мур-ршрут! Надеюсь, он понравился тебе так же, как мне - греться на этих карнизах и смотреть на прохожих.\n\n"
                            "Если хочешь сохранить этот маршрут на память или взять с собой в другие города - у меня есть милые сувениры: дневник путешествий для твоих заметок, открытки и многое другое😻\n\n"
                            "Загляни в гости:\n"
                            "📍 Невский пр., 56\n"
                            "📍 Малый пр., 12\n"
                            "📍 Или закажи на сайте: example.com\n"
                            "Мур-мур, до новых встреч в городе! 🐾",
                            kb=keyboard_back
                        )
                    else:
                        write_message(
                            sender,
                            "Мур? Я тебя не понимаю 🐱\nНапиши «Старт», чтобы начать!",
                            kb=keyboard
                        )
            except Exception as e:
                print(f"❌ Ошибка обработки события: {e}")

    except Exception as e:
        print(f"⚠️ LongPoll упал, пересоздаю через 5 сек: {e}")
        time.sleep(5)