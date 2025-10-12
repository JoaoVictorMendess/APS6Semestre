from deepface import DeepFace

#result = DeepFace.verify(img1_path = "img1.jpg", img2_path = "img2.jpg")
#verification = DeepFace.verify(img1_path = "img1.jpg", img2_path = "img2.jpg")
analysis = DeepFace.analyze(img_path = "img1.jpg", actions = ["age", "gender", "emotion", "race"])
print(analysis)