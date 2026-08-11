import plotly.express as px
import pandas as pd

class DataVisualizer:
    def __init__(self, dataset_name: str = 'gapminder'):
        """
        Loads a built-in Plotly dataset. Options include:
        'gapminder', 'iris', 'tips', or 'wind'.
        """
        try:
            self.df = getattr(px.data, dataset_name)()
            print(f"Loaded '{dataset_name}' dataset with {len(self.df)} rows.")
        except AttributeError:
            print(f"Error: Dataset '{dataset_name}' not found.")

    def create_scatter(self, x_col: str, y_col: str, color_col: str = None, hover_name: str = None):
        """Generates an interactive scatter plot."""
        fig = px.scatter(
            self.df, 
            x=x_col, 
            y=y_col, 
            color=color_col,
            hover_name=hover_name,
            log_x=True, 
            size_max=60,
            title=f"Scatter Plot: {y_col} vs {x_col}"
        )
        fig.show()

    def create_bar(self, x_col: str, y_col: str, color_col: str = None):
        """Generates an interactive bar chart of averages."""
        if color_col:
            agg_df = self.df.groupby([x_col, color_col], as_index=False)[y_col].mean()
        else:
            agg_df = self.df.groupby(x_col, as_index=False)[y_col].mean()
        
        fig = px.bar(
            agg_df, 
            x=x_col, 
            y=y_col, 
            color=color_col,
            barmode='group',
            title=f"Average {y_col} by {x_col}"
        )
        fig.show()
if __name__ == "__main__":
    viz_tool = DataVisualizer(dataset_name='gapminder')
    viz_tool.df = viz_tool.df[viz_tool.df['year'] == 2007]
    print("\nGenerating Scatter Plot...")
    viz_tool.create_scatter(
        x_col='gdpPercap', 
        y_col='lifeExp', 
        color_col='continent', 
        hover_name='country'
    )
    print("Generating Bar Chart...")
    viz_tool.create_bar(
        x_col='continent', 
        y_col='lifeExp'
    )