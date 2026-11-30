def check(text):
    while True:
        position1 = text.rfind('(')
        position2 = text.find(')', position1)

        if position1 == -1 and position2 == -1:
            break

        text = text.replace(text[position1:position2 + 1], '')
        text = text.replace(' .', '.').replace(' ,', ',')
        text  = ' '.join(text.split())
    return text

user_text = 'Падал     (куда он там падал) прошлогодний(значит очень старый) снег (а почему не дождь) () (() )    .'
print(check(user_text))