import io
import base64
import qrcode
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")


@app.get("/generate_qr/{patient_uuid}")
async def generate_qr(request: Request, patient_uuid: str):
    data_to_encode = f"https://your-medical-app.com/scan/{patient_uuid}"

    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(data_to_encode)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    buf = io.BytesIO()
    img.save(buf, format="PNG")

    img_base64 = base64.b64encode(buf.getvalue()).decode("utf-8")

    qr_data_uri = f"data:image/png;base64,{img_base64}"

    # return templates.TemplateResponse("qr_view.html", {
    #     "request": request,
    #     "qr_code_url": qr_data_uri,
    #     "patient_uuid": patient_uuid
    # })