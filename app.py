from pathlib import Path
import runpy

# نقطه ورود جایگزین: فقط score.py را اجرا میکند تا هر دو دستور زیر کار کنند:
#   streamlit run score.py
#   streamlit run app.py
runpy.run_path(str(Path(__file__).with_name("score.py")), run_name="__main__")
