
exec(open("Fixture_download.py").read())

import Login_page
import PySimpleGUI as sg
import csv
import time
import calendar
from datetime import datetime

sg.theme_global("BlueMono")

Current_Player_Username = Login_page.Login_page()
global filename
filename = rf"C:\Users\mdeav\PycharmProjects\Football Score Predictor Project\user_predictions\{Current_Player_Username}.csv"
user_points=[]
with open("user_points.csv", "r") as read:
    for row in csv.reader(read):
        user_points.append(row)
user_points = sorted(user_points, key=lambda l: l[1], reverse=True)
for x in range(len(user_points)):
    if user_points[x-1][0] == Current_Player_Username:
        global index
        index = x

global points
points = int
for x in user_points:
    if x[0] == Current_Player_Username:
        points = int(x[1])
        break
    else:
        pass


with open(filename, 'r') as csvfile:
    csv_read = [row for row in csv.reader(csvfile)]
    if len(csv_read) == 0:
        file_empty = True
    else:
        file_empty = False

def format_dict(dict):
    temp = []
    for row in dict:
        if row[1] == "date":
            formated_date = row[1]
            pass
        else:
            date = row[1]
            date_list = date.split("-")
            month = date_list[1]
            day = int(date_list[2])
            month = calendar.month_name[int(month[1])]

            if day == 1:
                text = "st"
            elif day == 2:
                text = "nd"
            elif day == 3:
                text = "rd"
            else:
                text = "th"

            formated_date = month + " " + str(day) + text

        if row[2] == "time":
            pass
        else:
            s = datetime.strptime(str(row[2]), "%H:%M:%S")
            row[2] = s.strftime("%I:%M %p")

        row[1] = formated_date

        temp.append(row)
    return temp


def get_games():
    current_time = time.time()
    time_limit_1, time_limit_2 = current_time, current_time + 604800
    with open('fixture_list.csv') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
        fixture_list = format_dict(csv_reader)
    with open("result_list.csv") as csv_file:
        result_dict = csv.reader(csv_file, delimiter=",")
        result_list = format_dict(result_dict)
    with open(filename) as r:
        predictions = csv.reader(r, delimiter=",")
        user_predictions = []
        for row in predictions:
            user_predictions.append(row)

    headers, Null = fixture_list.pop(0)[1:8], result_list.pop(0)[1:8]
    global to_display
    to_display = []
    if file_empty is False:
        for x in fixture_list:
            success = False
            if time_limit_2 > float(x[9]) > time_limit_1:
                for y in user_predictions:
                    if x[3] == y[2] and x[6] == y[5]:
                        success = True
                        break
                    else:
                        success = False

                if success:
                    to_display.append(y)
                if not success:
                    to_display.append(x[1:8])

    else:
        for x in fixture_list:
            if time_limit_2 > float(x[9]) > time_limit_1:
                to_display.append(x[1:8])

    row_height = 600 // (len(to_display) + 1)
    return sg.Frame(title="", layout=[[sg.Table(values=to_display, auto_size_columns=True, headings=headers,
                                                justification="c", num_rows=30, row_height=row_height, expand_x=True,
                                                enable_events=True, enable_click_events=True, key="Game_table",
                                                select_mode=sg.TABLE_SELECT_MODE_BROWSE)]])


class Main_Page():
    def __init__(self, Username, quick_user, global_leader, Private_leader, Test1, user_points):
        self.user_points = user_points
        self.Username = Username
        self.quick_user_information = quick_user
        self.Global_Leaderboard = global_leader
        self.Private_leaderboard = Private_leader
        self.test1 = Test1

    def add_prediction_to_table(self, row):

        with open(filename, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(to_display[row])

    def make_prediction(self, game_data, game_id):

        sg.theme_global("BlueMono")

        layout = [
            [sg.Text(text=(game_data[2])), sg.Spin(values=(0, 1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 10), key="home_score"),
             sg.Text("vs", font=(None, 10)), sg.Spin(values=(0, 1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 10), key="away_score"),
             sg.Text(text=game_data[5])],
            [sg.Button(button_text="Make Prediction", auto_size_button=True, key="make_prediction")]
        ]

        prediction_window = sg.Window("Prediction window", layout=layout, margins=(5, 5), finalize=True,
                                      element_justification="c", text_justification="c")

        prediction_window["make_prediction"].bind("<Return>", "_Enter")

        while True:
            event, values = prediction_window.read()

            if event == sg.WIN_CLOSED:
                break

            if event == "make_prediction" or "_Enter":
                score_home, score_away = values["home_score"], values["away_score"]
                user_prediction = [self.Username, game_data[2], score_home, score_away, game_data[5], game_id]
                to_display[int(game_id[0])][3], to_display[game_id[0]][4] = score_home, score_away
                prediction_window.close()
                self.add_prediction_to_table(game_id[0])

    def Layout_of_page(self):


        layout_frame1 = [
            [sg.Frame(title="", layout=quick_user_info_layout, size=(900, 60), title_location="n",
                      element_justification="c")],
            [sg.Frame("", [[get_games()]], pad=(5, 3),
                      title_location=sg.TITLE_LOCATION_TOP, size=(900, 600), element_justification="c")]
        ]

        layout_frame2 = [[sg.Frame(title="Global Leaderboard", layout=global_leaderboard_layout, title_location="n",
                                   pad=((0, 0), (0, 100)))],
                         [sg.Frame(title="Private Leaderboard", layout=private_leaderboard_layout, title_location="n")]]

        layout = [
            [sg.Frame("", layout_frame1),
             sg.Frame("", layout_frame2, title_location=sg.TITLE_LOCATION_TOP)], ]

        window = sg.Window("Football Predictor Game", layout, margins=(2, 2), finalize=True)

        while True:
            event, values = window.read()

            if event == sg.WIN_CLOSED:

                return


            if event == "Game_table" and values["Game_table"] != []:
                data_selected = [to_display[row] for row in values[event]]
                self.make_prediction(data_selected[0], values[event])

                window["Game_table"].update(to_display)
            else:
                pass

    def calculate_points(self, Username, user_points):

        global points

        with open("result_list.csv") as csv_file:
            result_dict = csv.reader(csv_file, delimiter=",")
            result_list = format_dict(result_dict)
        with open(filename) as r:
            predictions = csv.reader(r, delimiter=",")
            user_predictions = []
            for row in predictions:
                user_predictions.append(row)

        for x in user_predictions:
            success = False
            for y in result_list:
                if x[2] == y[3] and x[5] == y[6]:
                    if x[3] == y[4] and x[4] == y[5]:
                        print(x,y)
                        points = points+5
                        user_predictions.pop(0)
                    elif x[3] != y[4] and x[4] != y[5]:
                        points = points+0
                    else:
                        points = points + 2
                        user_predictions.pop(0)
            with open(filename, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerows(user_predictions)

            return points

quick_user_info_layout = [
    [sg.Column(layout=[
        [sg.Text(text=Current_Player_Username, pad=(75, None))]
    ]), sg.Column(layout=[
        [sg.Text(text="Points: "+ str(points), pad=(75, None))]
    ]), sg.Column(layout=[
        [sg.Text(text="global leaderboard position: "+str(index), pad=(75, None))]
    ])]
]
global_leaderboard_layout = [
    [sg.Table(values=user_points, headings=["username", "points"], auto_size_columns=True, display_row_numbers=False,
              justification="c")]
]
private_leaderboard_layout = [
    [sg.Table(values=user_points, headings=["username", "points"], auto_size_columns=True, display_row_numbers=False,
              justification="c")]
]

game_data_layout = [
    []
]

Application = Main_Page(Current_Player_Username, quick_user_info_layout, global_leaderboard_layout,
                        private_leaderboard_layout, game_data_layout, user_points)
Application.Layout_of_page()
new_user_points = Application.calculate_points(Current_Player_Username, user_points)

for x in user_points:
    if x[0] == Current_Player_Username:
        x[1] = new_user_points
with open("user_points.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(user_points)
