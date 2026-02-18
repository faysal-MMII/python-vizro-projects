import vizro
from vizro import Vizro
import vizro.models as vm
import vizro.plotly.express as px
import pandas as pd

medal_data = pd.DataFrame({
    "country": [
        "USA", "USSR/Russia", "Germany", "UK", "France",
        "China", "Australia", "Italy", "Hungary", "Sweden",
        "USA", "USSR/Russia", "Germany", "UK", "France",
        "China", "Australia", "Italy", "Hungary", "Sweden",
        "USA", "USSR/Russia", "Germany", "UK", "France",
        "China", "Australia", "Italy", "Hungary", "Sweden"
    ],
    "year": [
        1996, 1996, 1996, 1996, 1996,
        1996, 1996, 1996, 1996, 1996,
        2008, 2008, 2008, 2008, 2008,
        2008, 2008, 2008, 2008, 2008,
        2020, 2020, 2020, 2020, 2020,
        2020, 2020, 2020, 2020, 2020
    ],
    "gold": [
        44, 26, 20, 15, 15,
        16, 9, 13, 7, 2,
        36, 23, 16, 19, 11,
        51, 14, 8, 3, 4,
        39, 20, 10, 22, 10,
        38, 17, 10, 6, 3
    ],
    "silver": [
        32, 21, 18, 21, 29,
        22, 25, 10, 4, 5,
        38, 21, 10, 13, 21,
        21, 15, 9, 5, 5,
        41, 28, 11, 21, 12,
        32, 7, 10, 7, 6
    ],
    "bronze": [
        25, 16, 27, 16, 17,
        12, 17, 12, 6, 8,
        36, 22, 15, 15, 13,
        28, 17, 11, 3, 7,
        33, 23, 16, 22, 11,
        18, 22, 20, 7, 5
    ],
    "total": [
        101, 63, 65, 52, 61,
        50, 51, 35, 17, 15,
        110, 66, 41, 47, 45,
        100, 46, 28, 11, 16,
        113, 71, 37, 65, 33,
        88, 46, 40, 20, 14
    ],
    "continent": [
        "Americas", "Europe", "Europe", "Europe", "Europe",
        "Asia", "Oceania", "Europe", "Europe", "Europe",
        "Americas", "Europe", "Europe", "Europe", "Europe",
        "Asia", "Oceania", "Europe", "Europe", "Europe",
        "Americas", "Europe", "Europe", "Europe", "Europe",
        "Asia", "Oceania", "Europe", "Europe", "Europe"
    ]
})

sport_data = pd.DataFrame({
    "sport": [
        "Athletics", "Swimming", "Gymnastics", "Cycling", "Wrestling",
        "Boxing", "Shooting", "Rowing", "Judo", "Weightlifting",
        "Athletics", "Swimming", "Gymnastics", "Cycling", "Wrestling",
        "Boxing", "Shooting", "Rowing", "Judo", "Weightlifting"
    ],
    "year": [
        2000, 2000, 2000, 2000, 2000,
        2000, 2000, 2000, 2000, 2000,
        2020, 2020, 2020, 2020, 2020,
        2020, 2020, 2020, 2020, 2020
    ],
    "male_athletes": [
        212, 384, 98, 176, 344,
        286, 390, 448, 366, 260,
        198, 374, 95, 185, 288,
        186, 340, 420, 385, 196
    ],
    "female_athletes": [
        195, 305, 97, 50, 0,
        0, 185, 252, 180, 160,
        198, 305, 97, 128, 96,
        186, 150, 324, 262, 87
    ],
    "total_events": [
        47, 32, 18, 18, 21,
        12, 17, 14, 14, 15,
        48, 35, 18, 22, 18,
        13, 15, 14, 15, 10
    ],
    "medals_awarded": [
        141, 96, 54, 54, 63,
        36, 51, 42, 42, 45,
        144, 105, 54, 66, 54,
        39, 45, 42, 45, 30
    ]
})

host_data = pd.DataFrame({
    "city": ["Atlanta", "Sydney", "Athens", "Beijing", "London", "Rio", "Tokyo"],
    "country": ["USA", "Australia", "Greece", "China", "UK", "Brazil", "Japan"],
    "year": [1996, 2000, 2004, 2008, 2012, 2016, 2020],
    "athletes": [10318, 10651, 10625, 10942, 10568, 11238, 11656],
    "countries": [197, 199, 201, 204, 204, 206, 206],
    "sports": [26, 28, 28, 28, 26, 28, 33],
    "events": [271, 300, 301, 302, 302, 306, 339],
    "budget_billion": [1.7, 4.8, 11.0, 40.0, 15.0, 13.1, 15.4],
    "continent": ["Americas", "Oceania", "Europe", "Asia", "Europe", "Americas", "Asia"]
})

age_data = pd.DataFrame({
    "sport": ["Swimming", "Gymnastics", "Athletics", "Weightlifting", "Rowing",
              "Shooting", "Equestrian", "Sailing", "Boxing", "Cycling"],
    "avg_age_male": [22.1, 21.3, 26.4, 25.8, 27.2,
                     32.5, 38.2, 29.4, 24.1, 27.8],
    "avg_age_female": [19.8, 18.2, 25.1, 23.4, 25.8,
                       30.2, 36.4, 27.8, 23.5, 26.4],
    "youngest_champion": [14, 13, 18, 16, 19,
                          25, 22, 17, 17, 19],
    "oldest_champion": [28, 26, 35, 35, 38,
                        50, 61, 46, 37, 46]
})

page1 = vm.Page(
    title="Medal Counts",
    components=[
        vm.Graph(
            id="medal_bar",
            figure=px.bar(
                medal_data[medal_data["year"] == 2020].sort_values("gold", ascending=True),
                x="gold",
                y="country",
                color="continent",
                orientation="h",
                title="Gold Medals by Country - Tokyo 2020",
                labels={"gold": "Gold Medals", "country": "Country"}
            )
        ),
        vm.Graph(
            id="total_medals_scatter",
            figure=px.scatter(
                medal_data[medal_data["year"] == 2020],
                x="gold",
                y="total",
                color="continent",
                size="total",
                hover_name="country",
                title="Gold vs Total Medals - Tokyo 2020",
                labels={"gold": "Gold Medals", "total": "Total Medals"}
            )
        )
    ],
    controls=[
        vm.Filter(
            column="continent",
            targets=["medal_bar", "total_medals_scatter"]
        )
    ]
)

page2 = vm.Page(
    title="Medal Trends Over Time",
    components=[
        vm.Graph(
            id="gold_trend",
            figure=px.line(
                medal_data,
                x="year",
                y="gold",
                color="country",
                markers=True,
                title="Gold Medal Trends by Country (1996-2020)",
                labels={"gold": "Gold Medals", "year": "Year"}
            )
        ),
        vm.Graph(
            id="total_trend",
            figure=px.bar(
                medal_data,
                x="year",
                y="total",
                color="country",
                barmode="group",
                title="Total Medals by Country Over Time",
                labels={"total": "Total Medals", "year": "Year"}
            )
        )
    ],
    controls=[
        vm.Filter(
            column="country",
            targets=["gold_trend", "total_trend"]
        )
    ]
)

page3 = vm.Page(
    title="Sport Participation",
    components=[
        vm.Graph(
            id="gender_bar",
            figure=px.bar(
                sport_data[sport_data["year"] == 2020],
                x="sport",
                y=["male_athletes", "female_athletes"],
                barmode="group",
                title="Male vs Female Athletes by Sport - Tokyo 2020",
                labels={"value": "Athletes", "variable": "Gender"}
            )
        ),
        vm.Graph(
            id="events_scatter",
            figure=px.scatter(
                sport_data[sport_data["year"] == 2020],
                x="total_events",
                y="medals_awarded",
                size="male_athletes",
                hover_name="sport",
                title="Events vs Medals Awarded by Sport",
                labels={"total_events": "Total Events", "medals_awarded": "Medals Awarded"}
            )
        )
    ],
    controls=[
        vm.Filter(
            column="year",
            targets=["gender_bar", "events_scatter"]
        )
    ]
)

page4 = vm.Page(
    title="Host Cities",
    components=[
        vm.Graph(
            id="host_athletes",
            figure=px.bar(
                host_data,
                x="year",
                y="athletes",
                color="continent",
                text="city",
                title="Number of Athletes per Olympics",
                labels={"athletes": "Athletes", "year": "Year"}
            )
        ),
        vm.Graph(
            id="host_budget",
            figure=px.scatter(
                host_data,
                x="year",
                y="budget_billion",
                size="events",
                color="continent",
                hover_name="city",
                title="Olympic Budget Over Time (Billion USD)",
                labels={"budget_billion": "Budget (Billion USD)", "year": "Year"}
            )
        )
    ]
)

page5 = vm.Page(
    title="Athlete Age Analysis",
    components=[
        vm.Graph(
            id="age_bar",
            figure=px.bar(
                age_data,
                x="sport",
                y=["avg_age_male", "avg_age_female"],
                barmode="group",
                title="Average Athlete Age by Sport and Gender",
                labels={"value": "Average Age", "variable": "Gender"}
            )
        ),
        vm.Graph(
            id="age_range_scatter",
            figure=px.scatter(
                age_data,
                x="youngest_champion",
                y="oldest_champion",
                hover_name="sport",
                size="avg_age_male",
                title="Youngest vs Oldest Champions by Sport",
                labels={
                    "youngest_champion": "Youngest Champion Age",
                    "oldest_champion": "Oldest Champion Age"
                }
            )
        )
    ]
)

dashboard = vm.Dashboard(
    title="🏅 Olympic Games History Explorer",
    pages=[page1, page2, page3, page4, page5]
)

if __name__ == "__main__":
    Vizro().build(dashboard).run(debug=True)