import requests
from PIL import Image
from io import BytesIO
from config import HF_API_KEY

API_URL="https://router.huggingface.co/fal-ai/fal-ai/stable-diffusion-v3-medium"

def generate_image_from_text(prompt:str)->Image.Image:
    headers={"Authorization":f"Bearer {HF_API_KEY}"}
    payload={"imputs":prompt}

    try:
        response=requests.post(API_URL,headers=headers, json=payload, timeout=30)
        response.raise_for_status()

        if "image" in response.headers.get("Content-Type",""):
            image=Image.open(BytesIO(response.content))
            return image
        else:
            raise Exception("the response is not an image")
    except requests.exceptions.RequestException as e:
        raise Exception(f"Request failed: {e}")
    
    def main():
        print("welcome to the text to image generator")
        print("type exit to quit")

        while True:
            prompt=input("enter a description for the image you wan to generate:\n").string()
            if prompt.lower()=="exit":
                print("goodbye")
                break

            print("generating.......")
            try:
                image=generate_image_from_text(prompt)
                image.show()
                save_option=input("do you want to save the image?(yes/no)") .strip(),lower()
                if save_option=="yes":
                    file_name=input("enter a name for the image file without extension").strip()
                    file_name="".join(c for c in file_name if c.isalnum() or c in ("_","-")).rstrip()
                    image.save(f"{file_name}.png")
                    print(f"image saved as {file_name}.png")
            except Exception as e:
                print("An Error occurred")
        print("-"*80)
    if __name__=="__main__":
        main()

            
        



 
