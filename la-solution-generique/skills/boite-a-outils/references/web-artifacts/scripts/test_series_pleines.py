"""Banc du controle 7 de qa_artifact.py (series pleines, ordre 13/12/2026) : deux polarites."""
from qa_artifact import dessine_un_graphique, series_pointillees

POINTILLES = ['<path style="stroke-dasharray:4 3">', ".style('stroke-dasharray', '5 4')", "borderDash: [5, 5]",
              "ctx.setLineDash([4, 2])", "line: {dash: 'dot'}", "plt.plot(x, y, linestyle='--')", "ax.plot(x, ls=':')",
              "lineStyle: {type: 'dashed'}", '"strokeDash": [4, 4]', "plt.plot(x, y, 'r--')", "dashes=[5, 2]",
              "linestyle=(0, (5, 5))", "series.dashStyle = 'Dash'"]
PLEINS = ['<path style="stroke:#1f77b4;stroke-width:2">', "borderColor: '#e45756'", "plt.plot(x, y, linestyle='-')",
          "le mot dashboard et dash.colors[1]",
          'stroke-dasharray="none"', "stroke-dasharray: 0", "dashStyle: 'Solid'", "ctx.lineDashOffset = 0", "cls='--'"]
for t in POINTILLES:
    assert series_pointillees(t), t
for t in PLEINS:
    assert not series_pointillees(t), t
assert dessine_un_graphique("svg.call(d3.axisBottom(x))") and not dessine_un_graphique("<svg class=spinner>")
print("banc series pleines : %d pointilles detectes, %d pleins acceptes" % (len(POINTILLES), len(PLEINS)))
