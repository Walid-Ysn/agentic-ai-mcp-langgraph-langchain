"""Serveur MCP d’atelier, Streamable HTTP. Données de démonstration seulement."""
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("atelier-support", json_response=True, stateless_http=True)
@mcp.tool()
def rechercher_produit(modele: str) -> dict:
    """Retourne une indication de dépannage pour un modèle connu."""
    base={"PX-200":"Voyant papier clignotant : vérifier le bourrage via le capot arrière.","PX-300":"Voyant réseau : vérifier le Wi-Fi."}
    return {"modele":modele,"information":base.get(modele,"Modèle non référencé")}
@mcp.tool()
def calculer_garantie(date_achat: str, duree_mois: int=24) -> dict:
    """Calcule une date de fin indicative à partir d’une date ISO; exemple éducatif."""
    from datetime import date
    from dateutil.relativedelta import relativedelta
    fin=date.fromisoformat(date_achat)+relativedelta(months=duree_mois)
    return {"date_fin":fin.isoformat(),"duree_mois":duree_mois}
if __name__=="__main__": mcp.run(transport="streamable-http")
