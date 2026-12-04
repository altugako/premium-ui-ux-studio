# מדריך שימוש חוזר — v0.4
לכל אפליקציה פתחי Project נפרד ב-ChatGPT. הדביקי את core/MASTER_INSTRUCTIONS.md בהוראות הפרויקט והוסיפי את קובצי core, skills, modules, templates ואת benchmarks/RUBRIC.md. קישור למאגר אינו מבטיח טעינת הקבצים. צרפי רפרנס מקורי ותיאור המוצר. אין צורך ב-Claude Code.
## פרומפט פתיחה
> Activate Premium UI/UX Studio v0.4. קרא את ההנחיות והמודולים, אמת גישה לקבצים ולכלים. מוצר: [תיאור]. רפרנס: [מצורף]. שפה: עברית. אסטרטגיה: Premium Evolution. התחל Discovery. עצור בשלוש נקודות האישור. עדכן PROJECT_STATUS.md ואל תטען שבדיקה עברה ללא ראיות.
## תהליך
1. Discovery: קהל, משימות, דרישות.
2. Research: השראה ורפרנס מרכזי.
3. Design DNA: מדידות מול הערכות, מה לשמר ולשפר.
4. UX: תהליכים, מצבים, RTL ונגישות.
5. Direction: שלוש חלופות באותו תוכן; אישור כיוון.
6. High Fidelity: עיצוב מדיד ונכסים; אישור עיצוב.
7. Design System: רכיבים, tokens, רישיונות.
8. Development: מסך מייצג מאומת לפני הרחבה.
9. QA: צילומי דפדפן, פערים, תיקונים ובדיקות חוזרות.
10. Baseline: דוח ראיות ואישור מפורש של המשתמשת.
## המשך עבודה
בשיחה חדשה קרא PROJECT_STATUS.md והמשך מהשלב האחרון. אם העיצוב לא דומה לרפרנס, עצור פיתוח תכונות ובצע השוואת Actual מול Approved. אם נראה גנרי, בצע ביקורת עיצוב בהקשר נפרד. אם דפדפן חסום, דווח BLOCKED. אין לעדכן baseline אוטומטית.
## בדיקות
python -m pip install -r automation/requirements.txt
python -m playwright install chromium
python automation/fixture_test.py
להשוואה: python automation/visual_check.py http://localhost:5173 --reference approved.png --out qa-output
## פרטיות ומגבלות
אין להעלות רפרנסים, תמונות או קוד ניסוי פרטי למאגר ציבורי. הסקילים החיצוניים אינם מותקנים. ניסוי CSS משותף אינו הוכחה ליתרון של Skills. לצורך Benchmark עצמאי השתמשי בשלוש שיחות מבודדות, באותו מודל, תוכן, נכסים ותקציב.
