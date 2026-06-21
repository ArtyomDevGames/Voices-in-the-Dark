# Вы можете расположить сценарий своей игры в этом файле.

# Определение персонажей игры.
define G = Character('Good', color="#eeff00")
define E = Character('Evil', color="#800080")
define R = Character('Rage', color="#ff0000")
define L = Character('Love', color="#ff00bf")
define S = Character('Sad', color="#0004ff")
define A = Character('Apathy', color="#ffffff")
define H = Character('Human', color="#ffffff33")
define N = Character(what_italic=True)
define Al = Character('All mask', color="#ffffffff")
default Rage_points = 0
default Love_points = 0  
default Good_points = 0
default Sad_points = 0
default Evil_points = 0
default Apathy_points = 0
define slowdissolvePlus = Dissolve(2.0)
define slowdissolve = Dissolve(1.0)

# Дрожание (как у тебя уже есть)

transform subtle_shake2:
    ease 0.5 xoffset 7
    ease 0.5 xoffset -7
    repeat



transform subtle_shake:
    ease 1 xoffset 5
    ease 1 xoffset -5
    repeat

# Пульсация (страх, волнение)
transform heart_beat_with_size:
    ease 0.6 size (600, 600)
    ease 0.6 size (700, 700)
    repeat

# Медленное покачивание (грусть, усталость)
transform gentle_sway:
    ease 1.0 yoffset 10
    ease 1.0 yoffset -10
    repeat

# Исчезновение в ничто (апатия)
transform fade_to_void:
    alpha 1.0
    ease 3.0 alpha 0.0

transform left_side:
    size (350, 350)
    xalign 0.1
    yalign 0.5
    zoom 0.7

transform left_center:
    size (250, 250)
    xalign 0.3
    yalign 0.6
    zoom 0.8

transform center_pos:
    size (250, 250)
    xalign 0.5
    yalign 0.7
    zoom 0.9

transform right_center:
    size (250, 250)
    xalign 0.7
    yalign 0.6
    zoom 0.8

transform right_side:
    size (350, 350)
    xalign 0.9
    yalign 0.5
    zoom 0.7

transform top_center:
    size (350, 350)
    xalign 0.5
    yalign 0.1
    zoom 0.6
    alpha 0.8

label start:

    scene black room
    play music 'audio/Feb 12.mp3'

    N "{cps=40}He doesn't know what to do."
    N "{cps=40}Only dark."
    N "{cps=40}Who can help him?"
    H "{cps=40}Please, anyone..."

    show good mask at subtle_shake:
        size (600, 600)
        xalign 0.5
        yalign 0.0
    with pixellate
    with slowdissolve

    label good:
        G "{color=#ffff00}{cps=40}You're in pain. I understand."
        G "{color=#ffff00}{cps=40}But you must choose the right path. The just path."
        menu:
            

            "What is the right path?":
                G "{color=#ffff00}{cps=40}The path of forgiveness. The path of goodness."
                $ Good_points += 1
                jump good2

            "Why?":
                G "{color=#ffff00}{cps=40}Because it's better this way."
                $ Apathy_points += 1
                jump good2
            
            "No. You’re not right.":
                jump rage
    label good2:
        G "{color=#ffff00}{cps=40}Listen to me. Forgive those who hurt you."
        G "{color=#ffff00}{cps=40}Only then will you find peace."
        menu:

            "I agree.":
                $ Good_points += 1
                if Good_points >= 2:
                    jump good_end
                else:
                    G "{color=#ffff00}{cps=40}I'm glad you understand."
                    jump rage
            "Why?":
                G "{color=#ffff00}{cps=40}Because holding onto hate will destroy you."
                jump good2
            "No. You're wrong.":
                jump rage
        
    label good_end:
        window hide
        hide good
        show god_win
        with pixellate
        with slowdissolve
        pause 2.0 
        menu:
            "Play again?":
                stop music fadeout 2.0
                jump start
            "Quit":
                return
        
    label rage:
        hide good
        with pixellate
        show rage mask at subtle_shake2:
            size (600, 600)
            xalign 0.5
            yalign 0.0
        with pixellate
        with slowdissolve
        with hpunch
        R "{color=#ff0000}{cps=40}DON'T LET THEM!{/cps}{/color}"
        with hpunch
        R "{color=#ff0000}{cps=40}WE HAVE TO DESTROY THEM ALL!"
        menu:
            "YES!":
                with hpunch
                R "{color=#ff0000}{cps=40}EXACTLY!"
                $ Rage_points += 1
                jump rage2
            "Why?":
                with hpunch
                R "{color=#ff0000}{cps=40}BECAUSE IT'S FUN!"
                $ Apathy_points += 1
                jump rage2
            "No. You can't do that.":
                with hpunch
                R "{color=#ff0000}{cps=40}YOU ARE WEAK!"
                jump sad
    label rage2:
        with hpunch
        R "{color=#ff0000}{cps=40}AND THEY ALSO HAVE TO PAY US BACK!"
        menu:
            "LETS CRUSH THEM!":
                with hpunch
                R "{color=#ff0000}{cps=40}YES!"
                $ Rage_points += 1
                if Rage_points >= 2:
                    jump Rage_end
                else:
                    with hpunch
                    R "{color=#ff0000}{cps=40}I'M GLAD YOU UNDERSTAND!"
                    jump sad
            "Why?":
                with hpunch
                R "{color=#ff0000}{cps=40}ENOUGH QUESTIONS!"
                jump rage2
            "No. You can't do that.":
                with hpunch
                R "{color=#ff0000}{cps=40}YOU ARE WEAK!"
                jump sad
    label Rage_end:
        hide rage
        window hide
        show rag_win
        with pixellate
        with slowdissolve
        pause 2.0 
        menu:
            "Play again?":
                stop music fadeout 2.0
                jump start
            "Quit":
                return

    label sad:
        hide rage
        with pixellate
        show sad mask at gentle_sway:
            size (600, 600)
            xalign 0.5
            yalign 0.0
        with pixellate
        with slowdissolve
        S "{color=#0000ff}{cps=40}i'm not weak. am just."
        S "{color=#0000ff}{cps=40}want to be helpful."
        menu:
            "I understand you.":
                S "{color=#0000ff}{cps=40}really?"
                $ Sad_points += 1
                jump sad2
            "Why?":
                S "{color=#0000ff}{cps=40}because..."
                $ Apathy_points += 1
                jump sad2
            "No. You are weak.":
                S "{color=#0000ff}{cps=40}..."
                jump Love
    label sad2:
        S "{color=#0000ff}{cps=40}i wanted to be needed."
        S "{color=#0000ff}{cps=40}i didn't do anything wrong."
        menu:
            "I understand you.":
                S "{color=#0000ff}{cps=40}at least."
                S "{color=#0000ff}{cps=40}someone understands me."
                $ Sad_points += 1
                if Sad_points >= 2:
                    jump sad_end
                else:
                    S "{color=#0000ff}{cps=40}i glad you understand."
                    jump Love
            "Why?":
                S "{color=#0000ff}{cps=40}..."
                jump sad2
            "No. You are weak.":
                S "{color=#0000ff}{cps=40}..."
                jump Love
    label sad_end:
        window hide
        hide sad
        show sa_win
        with pixellate
        with slowdissolve
        pause 2.0
        menu:
            "Play again?":
                stop music fadeout 2.0
                jump start
            "Quit":
                return
    label Love:
        hide sad
        with pixellate
        show love mask at subtle_shake:
            size (600, 600)
            xalign 0.5
            yalign 0.0
        with pixellate
        with slowdissolve
        L "{color=#ff00ff}{cps=40}Oh, my poor thing... I see how much you suffer.)"
        L "{color=#ff00ff}{cps=40}But that's okay. Love is hurt.)"
        menu:
            "Yes. Love the best.":
                L "{color=#ff00ff}{cps=40}Yes i am.)"
                $ Love_points += 1
                jump Love2
            "Why?":
                L "{color=#ff00ff}{cps=40}Because love is the best thing."
                $ Apathy_points += 1
                jump Love2
            "No. I wont.":
                L "{color=#ff00ff}{cps=40}As you want."
                jump Evil
    label Love2:
        L "{color=#ff00ff}{cps=40}Also, if you accept all the hardships of love, you will be happy.)"
        menu:
            "Yes. Love the best.":
                L "{color=#ff00ff}{cps=40}You choose the right path.)"
                $ Love_points += 1
                if Love_points >= 2:
                    jump love_end
                else:
                    L "{color=#ff00ff}{cps=40}I glad you understand."
                    jump Evil
            "Why?":
                L "{color=#ff00ff}{cps=40}Enough questions, please.)"
                jump Love2
            "No. I wont.":
                L "{color=#ff00ff}{cps=40}What a pity."
                jump Evil
    label love_end:
        window hide
        hide love
        show lov_win
        with pixellate
        with slowdissolve
        pause 2.0
        menu:
            "Play again?":
                stop music fadeout 2.0
                jump start
            "Quit":
                return
    label Evil:
        hide love
        with pixellate
        show evil mask at subtle_shake:
            size (600, 600)
            xalign 0.5
            yalign 0.0
        with pixellate
        with slowdissolve
        E "{color=#800080}{cps=40}So..."
        E "{color=#800080}{cps=40}You already know..."
        E "{color=#800080}{cps=40}They must die..."
        menu:
            "I think so too...":
                E "{color=#800080}{cps=40}Of course..."
                $ Evil_points += 1
                jump Evil2
            "Why?":
                E "{color=#800080}{cps=40}Because you want it too..."
                $ Apathy_points += 1
                jump Evil2
            "No. You Evil.":
                E "{color=#800080}{cps=40}You too..."
                jump true_ending
    label Evil2:
        E "{color=#800080}{cps=40}We all want the same thing..."
        E "{color=#800080}{cps=40}Get rid of these dregs..."
        menu:
            "You're right.":
                E "{color=#800080}{cps=40}Sure..."
                $ Evil_points += 1
                if Evil_points >= 2:
                    jump evil_end
                else:
                    E "{color=#800080}{cps=40}I glad you understand..."
                    jump Evil2
            "Why?":
                E "{color=#800080}{cps=40}Enough..."
                jump Evil2
            "No. You evil.":
                E "{color=#800080}{cps=40}You too..."
                if Apathy_points >= 4:
                    jump Apathy_end
                else:
                    jump true_ending
    label evil_end:
        window hide
        hide evil
        show evi_win
        with pixellate
        with slowdissolve
        pause 2.0
        menu:
            "Play again?":
                stop music fadeout 2.0
                jump start
            "Quit":
                return
        label Apathy_end:
            hide evil
            with pixellate
            show apathy mask:
                size (600, 600)
                xalign 0.5
                yalign 0.0
            with pixellate
            with slowdissolve
            A "{cps=40}What is the meaning of your life?"
            menu:
                "I don't know.":
                    pass
                "I don't know.":
                    pass
                "I don't know.":
                    pass
            A "{cps=40}Then why look for meaning?"
            window hide
            hide apathy
            show apa_win
            with pixellate
            with slowdissolve
            pause 2.0
            menu:
                "Play again?":
                    stop music fadeout 2.0
                    jump start
                "Quit":
                    return
        label true_ending:
        hide evil with pixellate
        scene black with dissolve
        show good mask at left_side with dissolve
        show rage mask at left_center with dissolve
        show love mask at center_pos with dissolve
        show sad mask at right_center with dissolve
        show evil mask at right_side with dissolve
        show apathy mask at top_center with dissolve
    
        with slowdissolvePlus
        G "{color=#ffff00}{cps=40}We are all here."
        R "{color=#ff0000}{cps=40}FINALLY!"
        S "{color=#0000ff}{cps=40}nice."
        L "{color=#ff00ff}{cps=40}Oh my.)"
        E "{color=#800080}{cps=40}How predictable..."
        A "..."  
        Al "{cps=40}Who are you?"
        menu:
            "None of you":
                G "{color=#ffff00}{cps=40}What?"
                R "{color=#ff0000}{cps=40}NO WAY!"
                S "{color=#0000ff}{cps=40}Noooo."
                L "{color=#ff00ff}{cps=40}Why not me?)"
                E "{color=#800080}{cps=40}Am disappointed..."
                A "..." 
        pause 1.0
        

        H "{cps=40}You're just a voice in my head."
        hide good mask with dissolve and pixellate
        H "{cps=40}I'm the only one who decides what to do."
        hide rage mask with dissolve and pixellate
        H "{cps=40}Stop trying to force your opinion on me."
        hide love mask with dissolve and pixellate
        H "{cps=40}I have my own opinion."
        hide sad mask with dissolve and pixellate
        H "{cps=40}And it has nothing in common with yours."
        hide evil mask with dissolve and pixellate
        H "{cps=40}You're here because of me."
        hide apathy mask with dissolve and pixellate
        H "{cps=40}And here I decide."
        show tru_win
        with pixellate
        with slowdissolve
        pause 2.0
        menu:
            "Play again?":
                stop music fadeout 2.0
                jump start
            "Quit":
                return
    return
