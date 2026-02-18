import vizro
from vizro import Vizro
import vizro.models as vm
import vizro.plotly.express as px
import pandas as pd

genre_trends = pd.DataFrame({
    "genre": [
        "Pop", "Rock", "Hip-Hop", "EDM", "Country",
        "Pop", "Rock", "Hip-Hop", "EDM", "Country",
        "Pop", "Rock", "Hip-Hop", "EDM", "Country",
        "Pop", "Rock", "Hip-Hop", "EDM", "Country"
    ],
    "year": [
        2010, 2010, 2010, 2010, 2010,
        2015, 2015, 2015, 2015, 2015,
        2020, 2020, 2020, 2020, 2020,
        2024, 2024, 2024, 2024, 2024
    ],
    "streams_billions": [
        45.2, 38.5, 12.4, 8.3, 15.6,
        52.8, 32.1, 28.7, 18.4, 14.2,
        48.3, 24.5, 42.1, 25.8, 12.4,
        41.2, 18.7, 52.3, 32.4, 10.8
    ],
    "market_share": [
        37.6, 32.1, 10.3, 6.9, 13.0,
        36.2, 22.0, 19.7, 12.6, 9.7,
        31.6, 16.0, 27.5, 16.9, 8.1,
        26.5, 12.0, 33.6, 20.8, 6.9
    ]
})

artist_data = pd.DataFrame({
    "artist": [
        "Drake", "Ed Sheeran", "Post Malone", "Ariana Grande", "Bad Bunny",
        "The Weeknd", "Taylor Swift", "Justin Bieber", "Billie Eilish", "BTS"
    ],
    "total_streams_billions": [28.5, 24.3, 22.1, 20.8, 18.9, 18.2, 17.6, 16.4, 15.3, 14.7],
    "monthly_listeners_millions": [67.8, 58.2, 52.4, 68.3, 74.2, 85.4, 71.9, 56.7, 73.5, 69.1],
    "top_song_streams_billions": [3.8, 3.4, 2.9, 2.7, 2.5, 3.2, 2.8, 2.6, 2.4, 2.3],
    "genre": [
        "Hip-Hop", "Pop", "Hip-Hop", "Pop", "Latin",
        "R&B", "Pop", "Pop", "Alt-Pop", "K-Pop"
    ],
    "debut_year": [2009, 2011, 2015, 2013, 2016, 2010, 2006, 2009, 2015, 2013]
})

playlist_data = pd.DataFrame({
    "category": [
        "Workout", "Chill", "Party", "Study", "Sleep",
        "Commute", "Focus", "Mood Booster", "Throwback", "New Releases"
    ],
    "total_playlists": [145000, 238000, 198000, 167000, 89000,
                       134000, 156000, 201000, 178000, 142000],
    "avg_followers_thousands": [45.3, 67.8, 89.4, 34.2, 23.5,
                                56.7, 41.8, 72.3, 58.9, 94.2],
    "avg_tracks": [42, 38, 52, 28, 25, 35, 30, 45, 60, 48],
    "total_streams_billions": [18.5, 32.4, 28.7, 12.3, 8.9,
                               15.6, 14.2, 24.8, 19.3, 22.1]
})

regional_data = pd.DataFrame({
    "region": [
        "North America", "Europe", "Asia", "Latin America", "Africa",
        "North America", "Europe", "Asia", "Latin America", "Africa",
        "North America", "Europe", "Asia", "Latin America", "Africa"
    ],
    "year": [
        2015, 2015, 2015, 2015, 2015,
        2020, 2020, 2020, 2020, 2020,
        2024, 2024, 2024, 2024, 2024
    ],
    "users_millions": [
        85.3, 92.4, 45.6, 28.7, 12.4,
        124.8, 138.5, 98.4, 56.7, 34.2,
        152.3, 167.8, 145.6, 89.4, 67.8
    ],
    "avg_listening_hours": [
        18.5, 16.2, 22.3, 14.8, 12.5,
        22.4, 19.8, 26.7, 18.3, 15.6,
        25.8, 22.4, 29.5, 21.7, 18.9
    ],
    "premium_percentage": [
        42.3, 38.5, 28.4, 18.7, 12.3,
        51.2, 45.8, 35.6, 24.8, 16.7,
        58.4, 52.3, 42.7, 31.5, 22.4
    ]
})

audio_features = pd.DataFrame({
    "genre": ["Pop", "Rock", "Hip-Hop", "EDM", "Country", "Jazz", "Classical", "R&B"],
    "avg_tempo_bpm": [120, 115, 95, 128, 105, 110, 85, 90],
    "avg_energy": [0.68, 0.72, 0.65, 0.85, 0.58, 0.45, 0.35, 0.62],
    "avg_danceability": [0.72, 0.58, 0.78, 0.82, 0.64, 0.52, 0.38, 0.74],
    "avg_valence": [0.65, 0.58, 0.48, 0.72, 0.62, 0.55, 0.48, 0.52],
    "avg_acousticness": [0.25, 0.35, 0.15, 0.08, 0.68, 0.85, 0.92, 0.32]
})

page1 = vm.Page(
    title="Genre Popularity",
    components=[
        vm.Graph(
            id="genre_trend_line",
            figure=px.line(
                genre_trends,
                x="year",
                y="streams_billions",
                color="genre",
                markers=True,
                title="Genre Streaming Trends (2010-2024)",
                labels={"streams_billions": "Streams (Billions)", "year": "Year"}
            )
        ),
        vm.Graph(
            id="market_share_bar",
            figure=px.bar(
                genre_trends[genre_trends["year"] == 2024],
                x="genre",
                y="market_share",
                color="genre",
                title="Genre Market Share - 2024",
                labels={"market_share": "Market Share (%)", "genre": "Genre"}
            )
        )
    ],
    controls=[
        vm.Filter(
            column="genre",
            targets=["genre_trend_line"]
        )
    ]
)

page2 = vm.Page(
    title="Top Artists",
    components=[
        vm.Graph(
            id="artist_streams_bar",
            figure=px.bar(
                artist_data.sort_values("total_streams_billions", ascending=True),
                x="total_streams_billions",
                y="artist",
                color="genre",
                orientation="h",
                title="Most Streamed Artists (All-Time)",
                labels={"total_streams_billions": "Total Streams (Billions)", "artist": "Artist"}
            )
        ),
        vm.Graph(
            id="artist_listeners_scatter",
            figure=px.scatter(
                artist_data,
                x="total_streams_billions",
                y="monthly_listeners_millions",
                size="top_song_streams_billions",
                color="genre",
                hover_name="artist",
                title="Total Streams vs Monthly Listeners",
                labels={
                    "total_streams_billions": "Total Streams (Billions)",
                    "monthly_listeners_millions": "Monthly Listeners (Millions)"
                }
            )
        )
    ],
    controls=[
        vm.Filter(
            column="genre",
            targets=["artist_streams_bar", "artist_listeners_scatter"]
        )
    ]
)

page3 = vm.Page(
    title="Playlist Categories",
    components=[
        vm.Graph(
            id="playlist_bar",
            figure=px.bar(
                playlist_data.sort_values("total_streams_billions", ascending=True),
                x="total_streams_billions",
                y="category",
                color="category",
                orientation="h",
                title="Streaming by Playlist Category",
                labels={"total_streams_billions": "Streams (Billions)", "category": "Category"}
            )
        ),
        vm.Graph(
            id="playlist_scatter",
            figure=px.scatter(
                playlist_data,
                x="total_playlists",
                y="avg_followers_thousands",
                size="total_streams_billions",
                color="category",
                hover_name="category",
                title="Playlist Count vs Average Followers",
                labels={
                    "total_playlists": "Total Playlists",
                    "avg_followers_thousands": "Avg Followers (Thousands)"
                }
            )
        )
    ]
)

page4 = vm.Page(
    title="Regional Insights",
    components=[
        vm.Graph(
            id="regional_users_line",
            figure=px.line(
                regional_data,
                x="year",
                y="users_millions",
                color="region",
                markers=True,
                title="User Growth by Region (2015-2024)",
                labels={"users_millions": "Users (Millions)", "year": "Year"}
            )
        ),
        vm.Graph(
            id="regional_listening_bar",
            figure=px.bar(
                regional_data[regional_data["year"] == 2024],
                x="region",
                y="avg_listening_hours",
                color="region",
                title="Average Monthly Listening Hours by Region - 2024",
                labels={"avg_listening_hours": "Avg Listening Hours", "region": "Region"}
            )
        )
    ],
    controls=[
        vm.Filter(
            column="region",
            targets=["regional_users_line"]
        )
    ]
)

page5 = vm.Page(
    title="Audio Features Analysis",
    components=[
        vm.Graph(
            id="audio_features_radar",
            figure=px.bar(
                audio_features,
                x="genre",
                y=["avg_energy", "avg_danceability", "avg_valence"],
                barmode="group",
                title="Audio Features by Genre",
                labels={"value": "Score (0-1)", "variable": "Feature"}
            )
        ),
        vm.Graph(
            id="tempo_vs_energy",
            figure=px.scatter(
                audio_features,
                x="avg_tempo_bpm",
                y="avg_energy",
                size="avg_danceability",
                color="genre",
                hover_name="genre",
                title="Tempo vs Energy by Genre",
                labels={
                    "avg_tempo_bpm": "Average Tempo (BPM)",
                    "avg_energy": "Average Energy"
                }
            )
        )
    ]
)

dashboard = vm.Dashboard(
    title="🎵 Music Streaming Trends Dashboard",
    pages=[page1, page2, page3, page4, page5]
)

if __name__ == "__main__":
    Vizro().build(dashboard).run(debug=True)