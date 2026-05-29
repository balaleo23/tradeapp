---
name: add-alert
description: Scaffold a new alert type end-to-end (backend rule + Flutter UI). Use when the user wants to add a new kind of trading alert (e.g. price threshold, RSI crossover, volume spike).
disable-model-invocation: true
---

Accept $ARGUMENTS as the alert type name (e.g. `price-threshold`, `rsi-crossover`, `volume-spike`).

## Steps

1. **Ask the user** (if not already clear):
   - What condition triggers this alert? (e.g. "price crosses above X", "RSI drops below 30")
   - What data fields does it need from the tick? (price, volume, OHLC, etc.)
   - How should it appear in the Flutter UI? (card, badge, push notification title format)

2. **Backend — alert rule model** (`backend/app/models/alert.py`):
   - Add a new `AlertType` enum value.
   - Add a Pydantic schema for the rule's parameters.

3. **Backend — evaluation logic** (`backend/app/services/alert_engine.py`):
   - Implement an `evaluate_<alert_type>(tick, rule)` function.
   - Register it in the alert engine's dispatch map.

4. **Backend — API endpoint** (`backend/app/api/alerts.py`):
   - Add `POST /alerts` to create a rule of this type.
   - Add `DELETE /alerts/{id}` to remove it.

5. **Flutter — model** (`frontend/lib/models/alert_model.dart`):
   - Add the new alert type to the Dart enum.
   - Add the parameter fields to the model class.

6. **Flutter — UI widget** (`frontend/lib/widgets/alert_card.dart`):
   - Add a case for the new alert type in the card renderer.
   - Add a creation form in `frontend/lib/screens/create_alert_screen.dart`.

7. **Flutter — notification** (`frontend/lib/services/notification_service.dart`):
   - Add a title/body template for FCM notifications of this type.

8. After scaffolding, remind the user to:
   - Write a backend test for the evaluation logic.
   - Run `flutter analyze` to catch any Dart type errors.
