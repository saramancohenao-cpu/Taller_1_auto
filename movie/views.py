from django.shortcuts import render
from django.http import HttpResponse
import matplotlib.pyplot as plt
import matplotlib
import io
import urllib, base64

from .models import Movie

# Create your views here.
def home (request):
   # return HttpResponse('<h1>Welcome to home Page, sara manco</h1>')
   #return render (request,'home.html')
   #return render (request, 'home.html', {'name':'Sara Manco'})
   searchTerm = request.GET.get('searchMovie')
   if searchTerm:
       movies = Movie.objects.filter(title__icontains=searchTerm)
   else:
        movies = Movie.objects.all
   return render(request, 'home.html', {'searchTerm': searchTerm, 'movies': movies})

         

def about(request):
    return HttpResponse('<h1>Welcome to about page</h1>')

def signup(request):
    email = request.GET.get('email')
    return render(request, 'signup.html', {'email': email})


def statistics_view(request):
    matplotlib.use('Agg')
    # Obtener todas las películas
    all_movies = Movie.objects.all()

    # Crear un diccionario para almacenar la cantidad de películas por año
    movie_counts_by_year = {}

    # Filtrar las películas por año y contar la cantidad de películas por año
    for movie in all_movies:
        year = movie.year if movie.year else "None"
        if year in movie_counts_by_year:
            movie_counts_by_year[year] += 1
        else:
            movie_counts_by_year[year] = 1

    movie_counts_by_genre = {}
    for movie in all_movies:
        if movie.genre:
            first_genre = movie.genre.split(',')[0].strip()  # solo el primer género
            if first_genre in movie_counts_by_genre:
                movie_counts_by_genre[first_genre] += 1
            else:
                movie_counts_by_genre[first_genre] = 1
        else:
            movie_counts_by_genre['Unknown'] = movie_counts_by_genre.get('Unknown', 0) + 1
    
    fig, axes = plt.subplots(2, 1, figsize=(8, 10))
    # Ancho de las barras
    bar_positions_year = range(len(movie_counts_by_year))
    axes[0].bar(bar_positions_year, movie_counts_by_year.values(), width=0.5, color='skyblue', align='center')
    axes[0].set_title('Movies per Year')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Number of Movies')
    axes[0].set_xticks(list(bar_positions_year))
    axes[0].set_xticklabels(movie_counts_by_year.keys(), rotation=90)

    # --- Gráfica 2: Películas por género ---
    bar_positions_genre = range(len(movie_counts_by_genre))
    axes[1].bar(bar_positions_genre, movie_counts_by_genre.values(), width=0.5, color='lightgreen', align='center')
    axes[1].set_title('Movies per Genre (First Genre Only)')
    axes[1].set_xlabel('Genre')
    axes[1].set_ylabel('Number of Movies')
    axes[1].set_xticks(list(bar_positions_genre))
    axes[1].set_xticklabels(movie_counts_by_genre.keys(), rotation=90)

    # Ajustar espacio entre las gráficas
    plt.tight_layout()

    # Guardar la figura en un buffer
    buffer = io.BytesIO()
    fig.savefig(buffer, format='png')  # ← usa fig en lugar de plt
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()
    graphic = base64.b64encode(image_png).decode('utf-8')
    plt.close(fig)

    # Renderizar la plantilla con la imagen
    return render(request, 'statistics.html', {'graphic': graphic})