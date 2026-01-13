import google.generativeai as genai
genai.configure(api_key="AIzaSyCuPXj_ZuOqP2kuChVajVZ0LXPHVKI7P8A")
for m in genai.list_models():
    print(m.name)