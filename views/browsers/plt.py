import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path
import json
import logging
from utils.helpers import get_media_path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class MetricsVisualizer:
    def __init__(self):
        self.metric_colors = {
            "Answer Relevancy": "#2563eb",
            "Contextual": "#16a34a",
            "Faithfulness": "#7c3aed",
            "Ragas": "#ea580c",
            "Summary": "#0891b2",
            "Bias": "#64748b",
            "Toxicity": "#94a3b8"
        }

    def show_dashboard(self, metrics_data: dict, theme='light'):
        # Theme settings
        bg_color = '#1E212A' if theme == 'dark' else '#f0f0f0'
        text_color = '#e5e7eb' if theme == 'dark' else '#1f2937'
        grid_color = '#4b5563' if theme == 'dark' else '#d1d5db'
        paper_bgcolor = '#1E212A' if theme == 'dark' else '#ffffff'

        # Create subplots
        fig = make_subplots(
            rows=3, cols=2,
            row_heights=[0.25, 0.25, 0.5],
            column_widths=[0.7, 0.3],
            vertical_spacing=0.05,
            specs=[
                [{"type": "indicator", "colspan": 2}, None],
                [{"type": "bar", "colspan": 2}, None],
                [{"type": "bar"}, {"type": "table"}]
            ],
            subplot_titles=['', 'Metric Type Averages', 'Detailed Metrics by Domain']
        )

        # Add overall score indicator
        fig.add_trace(
            go.Indicator(
                mode="gauge+number",
                value=metrics_data['overall_score'],
                title={'text': "Overall Score", 'font': {'size': 28, 'color': text_color}},
                number={'font': {'size': 50, 'color': text_color}, 'suffix': ""},
                gauge={
                    'axis': {'range': [0, 1], 'tickwidth': 1, 'tickcolor': text_color},
                    'bar': {'color': "#2563eb"},
                    'bgcolor': "white",
                    'borderwidth': 2,
                    'bordercolor': text_color,
                    'steps': [
                        {'range': [0, 0.4], 'color': "lightgray"},
                        {'range': [0.4, 0.7], 'color': "gray"},
                        {'range': [0.7, 1], 'color': "darkgray"}
                    ]
                }
            ),
            row=1, col=1
        )

        # Add metric averages bar chart
        metric_names = list(metrics_data['metric_averages'].keys())
        metric_scores = list(metrics_data['metric_averages'].values())
        
        fig.add_trace(
            go.Bar(
                x=metric_names,
                y=metric_scores,
                text=[f"{v:.3f}" for v in metric_scores],
                textposition='auto',
                marker_color=[self.metric_colors[k] for k in metric_names],
                hovertemplate="Metric: %{x}<br>Average Score: %{y:.3f}<extra></extra>"
            ),
            row=2, col=1
        )

        # Prepare data for main chart and table
        sorted_domains = sorted(metrics_data['domain_scores'].items(), 
                              key=lambda x: (x[1]['metric_type'], x[0]))
        
        domains = []
        scores = []
        hover_texts = []
        colors = []
        
        for domain, details in sorted_domains:
            domains.append(domain)
            scores.append(details['score'])
            colors.append(self.metric_colors[details['metric_type']])
            
            hover_text = f"Domain: {domain}<br>"
            hover_text += f"Metric Type: {details['metric_type']}<br>"
            hover_text += f"Score: {details['score']:.3f}"
            
            if details.get('raw_scores'):
                hover_text += "<br><br>Raw Scores:<br>"
                for idx, score in enumerate(details['raw_scores'], 1):
                    hover_text += f"Score {idx}: {score:.3f}<br>"
                    
            hover_texts.append(hover_text)

        # Add main bar chart
        fig.add_trace(
            go.Bar(
                x=domains,
                y=scores,
                marker_color=colors,
                text=[f"{s:.2f}" for s in scores],
                textposition='auto',
                hovertext=hover_texts,
                hoverinfo='text',
            ),
            row=3, col=1
        )

        # Add table with all scores
        table_data = []
        for domain, details in sorted_domains:
            raw_scores_text = '<br>'.join([f"{s:.3f}" for s in details.get('raw_scores', [])]) or '-'
            table_data.append([
                domain,
                f"{details['score']:.3f}",
                raw_scores_text
            ])

        fig.add_trace(
            go.Table(
                header=dict(
                    values=['Domain', 'Score', 'Raw Scores'],
                    fill_color="#2563eb",
                    align='left',
                    font=dict(color='white', size=12)
                ),
                cells=dict(
                    values=list(zip(*table_data)),
                    align='left',
                    font=dict(size=11, color='black'),
                    fill_color='white',
                    height=30
                )
            ),
            row=3, col=2
        )

        # Update layout
        fig.update_layout(
            title={
                'text': "Metrics Evaluation Dashboard",
                'y':0.98,
                'x':0.5,
                'xanchor': 'center',
                'yanchor': 'top',
                'font': {'size': 24, 'color': text_color}
            },
            showlegend=False,
            plot_bgcolor=bg_color,
            paper_bgcolor=paper_bgcolor,
            font=dict(color=text_color),
            height=1400,
            margin=dict(t=100, r=20, b=50, l=50),
            hovermode='closest'
        )

        # Update axes
        fig.update_xaxes(gridcolor=grid_color, showgrid=True)
        fig.update_yaxes(gridcolor=grid_color, showgrid=True)
        
        # Update specific axes
        fig.update_xaxes(title_text="Metric Types", row=2, col=1)
        fig.update_yaxes(title_text="Score", range=[0, 1], row=2, col=1)
        
        fig.update_xaxes(title_text="Domains", tickangle=45, row=3, col=1)
        fig.update_yaxes(title_text="Score", range=[0, 1], row=3, col=1)

        # Show the figure
        fig.show()
        logging.info("Dashboard displayed in browser")

def main():
    try:
        # Read JSON data
        json_path = get_media_path(r"metrics_summary.json")
        
        with open(json_path) as f:
            metrics_data = json.load(f)
        
        # Create and display visualization
        visualizer = MetricsVisualizer()
        visualizer.show_dashboard(metrics_data, theme='dark')
        # Uncomment below line to show light theme
        # visualizer.show_dashboard(metrics_data, theme='light')
        
        logging.info("Visualization completed")
        
    except Exception as e:
        logging.error(f"Error in visualization: {str(e)}")
        raise

