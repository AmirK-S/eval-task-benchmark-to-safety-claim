While the conclusion matches the text of Decision D2, it is **not rigorously supported** by the underlying data in Section 1 because the ×1.067 ratio compares two different limit-calculation methods:

* **11,021/hr (MTP + option)** is an **interpolated** limit (where turn p95 reaches 10 s between the 177 and 197/min steps). Its strict lower bound (highest validated step) is **10,620/hr** ($177 \times 60$).
* **11,760/hr (Lightweight agent)** is a **lower bound** ($196 \times 60$), used because the rejected step (218/min) did not exceed the 10 s turn threshold.

Comparing like-for-like lower bounds gives a gain of **×1.107** ($11,760 / 10,620$), which exceeds the ×1.10 threshold. Thus, rejecting D2 on condition (a) relies on a methodological inconsistency. (Note also that full quality at rest was not measured.)