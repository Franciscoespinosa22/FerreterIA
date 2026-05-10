def recomendar(cliente, modelo, matriz, le, top_n=3):
    if cliente not in matriz.index:
        return "cliente no existe"

    vector=matriz.loc[cliente].value.reshape(1, -1)
    distancia, indice = modelo.kneighbors(vector, n_neighbors=top_n+1)
    vect=matriz.index[indice.flatten()[1:]]
    #lo interesante para el manejo de recomendaciones
    recomendaciones= matriz.loc[vect].mean().sort_values(ascending=False)
    productos =le.inverse_transform(recomendaciones.index.astype(int))
    return productos[:top_n]