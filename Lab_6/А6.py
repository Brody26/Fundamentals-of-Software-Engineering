from collections import Counter
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


def load_users_data(filename='users.xml'):
    try:
        tree = ET.parse(filename)
        users = []
        for user_elem in tree.getroot().findall('user'):
            users.append({
                'user_id': int(user_elem.findtext('user_id', default='0').strip()),
                'name': user_elem.findtext('name', default='').strip(),
                'age': int(user_elem.findtext('age', default='0').strip()),
                'weight': int(user_elem.findtext('weight', default='0').strip()),
                'fitness_level': user_elem.findtext('fitness_level', default='').strip(),
                'workouts': [],
            })
        return users
    except FileNotFoundError:
        print(f'Файл {filename} не найден')
        return []


def load_workout_data(filename='workouts.xml'):
    try:
        tree = ET.parse(filename)
        workouts = []
        for workout_elem in tree.getroot().findall('workout'):
            workouts.append({
                'workout_id': int(workout_elem.findtext('workout_id', default='0').strip()),
                'user_id': int(workout_elem.findtext('user_id', default='0').strip()),
                'date': workout_elem.findtext('date', default='').strip(),
                'type': workout_elem.findtext('type', default='').strip(),
                'duration': int(workout_elem.findtext('duration', default='0').strip()),
                'distance': float(workout_elem.findtext('distance', default='0').strip()),
                'calories': int(workout_elem.findtext('calories', default='0').strip()),
                'avg_heart_rate': int(workout_elem.findtext('avg_heart_rate', default='0').strip()),
                'intensity': workout_elem.findtext('intensity', default='').strip(),
            })
        return workouts
    except FileNotFoundError:
        print(f'Файл {filename} не найден')
        return []


def attach_workouts_to_users(users, workouts):
    users_by_id = {u['user_id']: u for u in users}
    for u in users:
        u['workouts'] = []
    for w in workouts:
        user = users_by_id.get(w['user_id'])
        if user is not None:
            user['workouts'].append(w)


def get_stats(users, workouts):
    print('ОБЩАЯ СТАТИСТИКА')
    print('=' * 30)

    if not workouts:
        print('Нет данных о тренировках')
        return

    all_cal = sum(w['calories'] for w in workouts)
    all_time = sum(w['duration'] for w in workouts)
    all_distance = sum(w['distance'] for w in workouts)

    print(f'Всего тренировок: {len(workouts)}')
    print(f'Всего пользователей: {len(users)}')
    print(f'Сожжено калорий: {all_cal}')
    print(f'Общее время: {all_time / 60:.1f} часов')
    print(f'Пройдено дистанции: {all_distance:.1f} км\n')


def analyze_user_activity(users, workouts=None):
    if workouts is not None:
        attach_workouts_to_users(users, workouts)

    stats = {}
    for user in users:
        user_id = user['user_id']
        user_workouts = user.get('workouts', [])
        stats[user_id] = {
            'name': user['name'],
            'fitness_level': user['fitness_level'],
            'workout_count': len(user_workouts),
            'calories': sum(w['calories'] for w in user_workouts),
            'duration': sum(w['duration'] for w in user_workouts),
        }

    top_users = sorted(stats, key=lambda x: stats[x]['workout_count'], reverse=True)[:3]
    print('ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:')
    for rank, item in enumerate(top_users, start=1):
        print(f" {rank}. {stats[item]['name']} ({stats[item]['fitness_level']}):")
        print(f"    Тренировок: {stats[item]['workout_count']}")
        print(f"    Калорий: {stats[item]['calories']}")
        print(f"    Время: {(stats[item]['duration'] / 60):.1f} часов")
    print()


def analyze_workout_types(workouts):
    if not workouts:
        print('Нет данных о тренировках')
        return

    stats = {}
    for workout in workouts:
        workout_type = workout['type']
        if workout_type not in stats:
            stats[workout_type] = {
                'workout_count': 0,
                'calories': 0,
                'duration': 0,
            }

        stats[workout_type]['workout_count'] += 1
        stats[workout_type]['calories'] += workout['calories']
        stats[workout_type]['duration'] += workout['duration']

    total_workouts = len(workouts)

    print('РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:')
    for workout_type, data in stats.items():
        count = data['workout_count']
        share = count / total_workouts * 100
        avg_duration = round(data['duration'] / count)
        avg_calories = round(data['calories'] / count)
        label = workout_type[:1].upper() + workout_type[1:] if workout_type else workout_type

        print(f'{label}: {count} тренировок ({share:.1f}%)')
        print(f'   Средняя длительность: {avg_duration} мин')
        print(f'   Средние калории: {avg_calories} ккал')
    print()


def find_user_workouts(users, user_name, workouts=None):
    user = next(
        (u for u in users if u['name'].strip().lower() == user_name.strip().lower()),
        None,
    )
    if user is None:
        return []
    if workouts is not None:
        return [w for w in workouts if w['user_id'] == user['user_id']]
    return list(user.get('workouts', []))


def analyze_user(user, workouts):
    if user is None:
        print('Пользователь не найден')
        return

    user_workouts = [w for w in workouts if w['user_id'] == user['user_id']]
    count = len(user_workouts)
    total_calories = sum(w['calories'] for w in user_workouts)
    total_hours = sum(w['duration'] for w in user_workouts) / 60
    total_distance = sum(w['distance'] for w in user_workouts)
    avg_calories = round(total_calories / count) if count else 0

    type_counts = Counter(w['type'] for w in user_workouts)
    favorite_type = type_counts.most_common(1)[0][0] if type_counts else 'нет данных'

    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print('=' * 45)
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f'Тренировок: {count}')
    print(f'Сожжено калорий: {total_calories}')
    print(f'Общее время: {total_hours:.1f} часов')
    print(f'Пройдено дистанции: {total_distance:.1f} км')
    print(f'Средние калории за тренировку: {avg_calories}')
    print(f'Любимый тип тренировки: {favorite_type}\n')


def plot_workout_types(workouts):
    if not workouts:
        return

    counts = {}
    for w in workouts:
        w_type = w['type']
        counts[w_type] = counts.get(w_type, 0) + 1

    plt.figure(figsize=(7, 7))
    plt.pie(counts.values(), labels=counts.keys(), autopct='%1.1f%%', startangle=90)
    plt.title('Распределение типов тренировок')
    plt.tight_layout()
    plt.show()


def plot_user_activity(users):
    if not users:
        return

    data = sorted(
        ((u['name'], len(u.get('workouts', []))) for u in users),
        key=lambda item: item[1],
        reverse=True,
    )
    names = [item[0] for item in data]
    counts = [item[1] for item in data]

    plt.figure(figsize=(10, 5))
    bars = plt.bar(names, counts, color='#a6dcef')
    plt.title('Активность пользователей (количество тренировок)')
    plt.xlabel('Пользователи')
    plt.ylabel('Количество тренировок')
    plt.xticks(rotation=45, ha='right')

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f'{int(height)}',
            ha='center',
            va='bottom',
        )

    plt.tight_layout()
    plt.show()


def plot_workout_efficiency(workouts):
    if not workouts:
        return

    totals = {}
    for w in workouts:
        w_type = w['type']
        if w_type not in totals:
            totals[w_type] = {'calories': 0, 'duration': 0}
        totals[w_type]['calories'] += w['calories']
        totals[w_type]['duration'] += w['duration']

    efficiency = sorted(
        (
            (w_type, vals['calories'] / vals['duration'])
            for w_type, vals in totals.items()
            if vals['duration'] > 0
        ),
        key=lambda item: item[1],
        reverse=True,
    )

    labels = [item[0] for item in efficiency]
    values = [item[1] for item in efficiency]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(labels, values, color='#a84ca8')
    plt.title('Эффективность тренировок (калории/минуту)')
    plt.xlabel('Тип тренировки')
    plt.ylabel('Калории в минуту')
    plt.xticks(rotation=30, ha='right')

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f'{height:.2f}',
            ha='center',
            va='bottom',
        )

    plt.tight_layout()
    plt.show()


def plot_user_calories_comparison(users):
    if not users:
        return

    color_map = {
        'продвинутый': '#ff5252',
        'средний': '#ffbf3f',
        'начальный': '#4caf50',
    }

    data = []
    for u in users:
        total_cal = sum(w['calories'] for w in u.get('workouts', []))
        level = u['fitness_level'].strip().lower()
        data.append((u['name'], total_cal, level))

    data.sort(key=lambda item: item[1], reverse=True)

    names = [item[0] for item in data]
    calories = [item[1] for item in data]
    colors = [color_map.get(item[2], '#9e9e9e') for item in data]

    plt.figure(figsize=(10, 5))
    bars = plt.bar(names, calories, color=colors)
    plt.title('Сравнение пользователей по общим затраченным калориям')
    plt.xlabel('Пользователи')
    plt.ylabel('Общие калории')
    plt.xticks(rotation=45, ha='right')

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f'{int(height):,}',
            ha='center',
            va='bottom',
        )

    legend_handles = [
        Patch(color='#ff5252', label='Продвинутый'),
        Patch(color='#ffbf3f', label='Средний'),
        Patch(color='#4caf50', label='Начальный'),
    ]
    plt.legend(handles=legend_handles)

    plt.tight_layout()
    plt.show()


def main():
    users = load_users_data()
    workouts = load_workout_data()
    attach_workouts_to_users(users, workouts)

    get_stats(users, workouts)
    analyze_user_activity(users)
    analyze_workout_types(workouts)

    target_name = input('Введите имя пользователя, чтобы узнать детальный анализ: ')
    user = next((u for u in users if u['name'].lower() == target_name.lower()), None)
    user_workouts = find_user_workouts(users, target_name, workouts)
    analyze_user(user, user_workouts)

    plot_workout_types(workouts)
    plot_user_activity(users)
    plot_workout_efficiency(workouts)
    plot_user_calories_comparison(users)


main()