#================================================================================#
#                              ИГРА: «ЧЕРНУХА»                                   #
#================================================================================#

# --- Определение персонажей ---
define p = Character("[player_name]", color="#c8ffc8", image="hero_archive")
define ded = Character("Дед", color="#f0d9b5", image="ded")
define babka = Character("Бабушка", color="#f0e6d2", image="babka")
define sos = Character("Соседка", color="#e0c0a0", image="sos")
define petya = Character("Петя", color="#d0ffd0")
define vova = Character("Вова", color="#ffd0d0", image="druzha")
define ghost_voice = Character("Голос", color="#a0a0ff", image="mystery")

#================================================================================#
#                              ОПРЕДЕЛЕНИЕ ИЗОБРАЖЕНИЙ                           #
#================================================================================#
image ded = "images/heroes/ded.png"
image babka = "images/heroes/babka.png"
image sos = "images/heroes/sos.png"
image vova = "images/heroes/druzha.png"
image mystery = "images/heroes/mystery.png"
image hero_archive = "images/heroes/hero_archive.png"

image bg black_bg = "images/bg/black_bg.png"
image bg road_dusty = "images/bg/bg_road_dusty.png"
image bg kitchen_old = "images/bg/bg_kitchen_old.png"
image bg garden_faded = "images/bg/bg_garden_faded.png"
image bg well_old = "images/bg/bg_well_old.png"
image bg meadow_dead = "images/bg/bg_meadow_dead.png"
image bg road_dirt = "images/bg/bg_road_dirt.png"
image bg berry_bushes = "images/bg/bg_berry_bushes.png"
image bg bathhouse_dark = "images/bg/bg_bathhouse_dark.png"
image bg village_burned = "images/bg/bg_village_burned.png"
image bg road_empty = "images/bg/bg_road_empty.png"

#================================================================================#
#                                ОСНОВНОЙ СЦЕНАРИЙ                               #
#================================================================================#

label start:
    call screen difficulty_menu

    $ player_name = "Петя"
    $ karma = 0

    # ЭКРАН 1
    show bg road_dusty with fade
    show ded at left
    ded "Вот, почти приехали. За тем перелеском уже Чернуха. Три двора, колодец и собака у каждого — вот и вся жизнь."
    ded "Раньше гармошки гремели, свадьбы гуляли, а теперь — эхо одно. Ну да ничего."
    ded "Воздух зато честный, глина под ногтями — тоже правда. Ты, небось, всё в телефоне сидишь, а?"

    menu:
        "Попробую без него, дед. Тут и правда дышится легче.":
            $ karma += 1
            ded "Вот и славно. Скука — она как утро: тихая, зато светлая."
        "Не знаю... Без телефона скучно.":
            $ karma -= 1 if difficulty == "easy" else (2 if difficulty == "medium" else 3)
            ded "Скука… опасная штука. От скуки и в лес потянет — а там не все обратно идут."

    ded "Чернуха всех помнит. И тех, кто приехал, и тех, кто остался."

    p "{i}Дорога казалась бесконечной. Дед не просто ехал — будто вёл меня куда-то, где время остановилось. Чем ближе к деревне, тем гуще становился воздух.{/i}"

    hide ded
    jump screen_2

#================================================================================#
label screen_2:
    show bg kitchen_old with dissolve
    show babka at center
    play music "assets/music/nostalgia.ogg"
    babka "Господи, какой вырос! Проходи, родной. С дороги небось проголодался? Вот, с печи блины — горячие, душистые!"
    p "Пахнет вкусно, бабушка."
    babka "Это не пахнет — это жизнь говорит. Ешь, внучек. Пока горячее — всё живое."
    pause 1.0
    babka "А в городе-то как? Всё сверкает, шумит?"
    menu:
        "Там шумно. А здесь тише, даже муху слышно.":
            $ karma += 1
            babka "Вот и слушай. Тишина многое шепчет, если не перебивать."
        "Конечно, у нас веселее.":
            $ karma -= 1 if difficulty == "easy" else (2 if difficulty == "medium" else 3)
            babka "Весело, говоришь... Только радость без корней — не живёт долго."
    babka "Завтра пойдёшь к речке. Глянешь, что от прошлого осталось. Только в лес не ходи. Он нынче смотрит."

    p "{i}В доме пахло печью, и будто временем. Всё казалось настоящим, но где-то в глубине я чувствовал — что-то не так. Кот смотрел, не мигая, будто ждал, когда я пойму.{/i}"

    hide babka
    jump screen_3

#================================================================================#
label screen_3:
    show bg garden_faded with dissolve
    show sos at left
    sos "Ой, да это кто ж у нас? Внук-то бабкин! Я всё ей говорю — привози, пусть родную землю вспомнит."
    sos "Тут воздух сладкий, речка добрая... если не подходить к омуту."
    p "Какому омуту?"
    sos "Там, где собаки воют. Там души гуляют, не ушедшие. Вот тебе грибочек. Мухоморчик. Сладкий, как яблоко. Съешь — и сны увидишь правильные."
    menu:
        "Спасибо, но я не буду.":
            $ karma += 1
            sos "Правильно, не каждому сон по силам. Но он сам тебя найдет, когда время придёт."
        "Ну… ладно, попробую.":
            $ karma -= 1 if difficulty == "easy" else (2 if difficulty == "medium" else 3)
            sos "Молодец, не боишься. Гриб — как правда: горчит, но лечит. Только молчи, пока петух не крикнет."

    p "{i}Её глаза были, как вода в колодце — мутные, но глубокие. Я чувствовал, что она знает больше, чем говорит. Мухомор пах, как железо.{/i}"

    hide sos
    jump screen_4

#================================================================================#
label screen_4:
    show bg well_old with dissolve
    play sound "assets/sounds/wailing_from_well.wav"
    p "Эй... кто там?"
    ghost_voice "Мы. Те, кто остался. Не мешай. Нам здесь тихо. А тебе зачем пришёл?"
    menu:
        "Хотел помочь.":
            $ karma += 1
            ghost_voice "Помочь нельзя тому, кто не живёт. Помни это."
        "Просто интересно.":
            $ karma -= 1 if difficulty == "easy" else (2 if difficulty == "medium" else 3)
            ghost_voice "Любопытство — плохая свеча. Светит ярко, да быстро гаснет."
    "Шум воды, тишина. Звук ветра."

    p "{i}Я стоял, глядя в колодец, и мне показалось — он глядит в ответ. Воздух стал холоднее, будто земля дышала.{/i}"

    hide ghost_voice
    jump screen_5

#================================================================================#
label screen_5:
    show bg meadow_dead with dissolve
    show hero_archive at left 
    p "Эй…"
    menu:
        "Погладить коня.":
            $ karma += 1
            "Конь не двигается, но кожа дрожит."
            ghost_voice "Не трогай. Он уже там, где тебе не место."
        "Кинуть камень.":
            $ karma -= 1 if difficulty == "easy" else (2 if difficulty == "medium" else 3)
            "Гулкий удар. Конь неподвижен. Из травы вылетает ворон."
            ghost_voice "Вот так и рождается мёртвая тишина. Из страха."

    p "{i}После этого поле казалось чужим. Даже ветер обходил его стороной.{/i}"

    hide hero_archive  
    jump screen_6

#================================================================================#
label screen_6:
    show bg road_dirt with dissolve
    show vova at right
    petya "А вот и ты! Мы думали, не дойдёшь."
    vova "Видал, какой стал? В мешок с углём залез! Теперь страшный."
    menu:
        "Да ладно, прикольно выглядишь.":
            $ karma += 1
            vova "Вот и правильно! Не боишься — значит свой. Тут грязь у всех — только у кого-то снаружи, у кого-то внутри."
        "Вы что, совсем двинулись?":
            $ karma -= 1 if difficulty == "easy" else (2 if difficulty == "medium" else 3)
            petya "Городской, значит… чистенький. Лес таких не любит."

    "Смех переходит в хрип."

    p "{i}Их смех застрял в воздухе, будто его кто-то держал. Один из них подмигнул мне… не тем глазом.{/i}"

    hide vova
    jump screen_7

#================================================================================#
label screen_7:
    show bg berry_bushes with dissolve
    p "Куст смородины. Ягоды блестят. Герой срывает одну — превращается в жука."
    p "Что за…"
    babka "Собери побольше! Варенье будет!"
    menu:
        "Тут не ягоды, а жуки, бабушка!":
            $ karma += 1
            babka "Не смотри, что видишь. Делай, что велено. Тогда и жуки сладкими станут."
        "Хорошо, соберу.":
            $ karma -= 1 if difficulty == "easy" else (2 if difficulty == "medium" else 3)
            "Жуки копошатся."
            "Шёпот: Молодец. Корм собрал."

    p "{i}Сладкий запах ягод превратился в гниль. Казалось, кусты дышат, будто им больно.{/i}"

    jump screen_8

#================================================================================#
label screen_8:
    show bg bathhouse_dark with dissolve
    play music "assets/music/whispering.ogg"
    p "Холод. Полки пусты. На верхней полке — силуэт человека."
    show mystery at center
    ghost_voice "Ты опоздал. Всё давно перегорело. Зачем пришёл?"
    menu:
        "Хочу понять, что происходит.":
            $ karma += 1
            ghost_voice "Тогда смотри сердцем. Всё, что было, — память. Всё, что осталось, — пепел."
        "Просто… посмотреть.":
            $ karma -= 1 if difficulty == "easy" else (2 if difficulty == "medium" else 3)
            ghost_voice "Смотреть... Смотреть, как горит дом... Никто не двинулся. Ты тоже не двинулся."

    p "{i}От его слов в груди стало тяжело. Казалось, что дым всё ещё здесь. Внутри меня.{/i}"

    hide mystery
    jump screen_9

#================================================================================#
label screen_9:
    show bg village_burned with dissolve
    p "Где все…?"
    show ded at center
    ded "Все там, где глина и пепел смешались. Ты просто смотрел на них по-другому."
    menu:
        "Значит, всё это был сон?":
            $ karma += 1
            ghost_voice "Сон — это то, что спасает. Проснёшься — значит, выжил."
        "Я не хочу, чтобы это закончилось.":
            $ karma -= 1 if difficulty == "easy" else (2 if difficulty == "medium" else 3)
            ghost_voice "Тогда останься. Сны ведь любят тех, кто боится утра."
    hide ded
    p "{i}Ветер уносил пепел, и мне казалось — это люди. Все, кого я видел, растворялись в сером небе.{/i}"

    jump screen_10

#================================================================================#
label screen_10:
    show bg village_burned with dissolve

    if karma >= 0:
        show babka at center
        babka "Ну вот, внучек. Всё позади. Добрым шагом дойдёшь к свету. Ты выбрал путь, который ведёт прочь от тьмы."
        menu:
            "Я готов уйти.":
                babka "Тогда иди. И помни: не вся тьма злая. Иногда она просто спит. Но ты нашёл свет."
                jump ending_good
    else:
        show babka at center
        babka "Ну вот, внучек. Всё позади. Злым шагом останешься в тени. Ты выбрал путь, который ведёт внутрь тьмы."
        menu:
            "Я останусь.":
                babka "Тогда спи, дитятко. Чернуха приглядит. Она любит тех, кто не боится остаться в ней навсегда."
                jump ending_bad

#================================================================================#
label ending_good:
    hide bg village_burned
    show bg black_bg with dissolve
    p "Я иду по дороге. Всё сожжённое — позади. Я помню."
    "Финал: Выживание"
    return

label ending_bad:
    hide bg village_burned
    show bg black_bg with dissolve
    p "Я остался. Здесь холодно. Здесь тихо. Здесь — я."
    "Финал: Забвение"
    return