
## 5. Functional test cases

### TC-FUN-001 - View the trips list

| Step | Action | Expected result |
|---|---|---|
| 1 | Open the Trip Planner UI. | The **My Trips** page is visible. |
| 2 | Review the sample trip cards. | Each sample trip card displays its trip name, destination, date range, and available **View Details**, **Edit**, and **Delete** actions. |
| 3 | Select **View Details** on a trip card. | The selected trip's details page opens and displays the same trip name. |
| 4 | Select **Back to Trips**. | The **My Trips** page is visible again. |

### TC-FUN-002 - Create a trip with valid values

| Step | Action | Expected result |
|---|---|---|
| 1 | On **My Trips**, select **Create Trip**. | The **Create New Trip** form is displayed. |
| 2 | Enter a unique trip name, destination, start date, and end date. | Each entered value is visible in its corresponding field. |
| 3 | Select **Create Trip**. | The form closes and the new trip card appears in the list. |
| 4 | Review the new trip card. | It displays the entered trip name, destination, and date range. |
| 5 | Select **View Details** on the new trip card. | The details page displays the entered trip name, destination, start date, and end date. |

### TC-FUN-003 - Require all trip fields

| Step | Action | Expected result |
|---|---|---|
| 1 | On **My Trips**, select **Create Trip**. | The **Create New Trip** form is displayed. |
| 2 | Leave all fields empty and select **Create Trip**. | The browser prevents submission; the form remains visible and the required fields are invalid. |
| 3 | Return to **My Trips** using **Cancel**. | The trip list is displayed and no blank trip has been added. |

### TC-FUN-004 - Cancel trip creation

| Step | Action | Expected result |
|---|---|---|
| 1 | On **My Trips**, select **Create Trip**. | The **Create New Trip** form is displayed. |
| 2 | Enter values in the trip fields. | The entered values are visible in the form. |
| 3 | Select **Cancel**. | The form closes and the trip list is displayed. |
| 4 | Review the list for the entered trip name. | No trip with that name is displayed. |

### TC-FUN-005 - Edit a trip

| Step | Action | Expected result |
|---|---|---|
| 1 | On **My Trips**, select **Edit** on a sample trip card. | The **Edit Trip** form is displayed with the selected trip's current values. |
| 2 | Change the trip name, destination, or dates. | The changed values are visible in their corresponding fields. |
| 3 | Select **Save Changes**. | The form closes and the trip list is displayed. |
| 4 | Review the edited trip card. | The card displays the updated values and no longer displays the previous name or values that were changed. |
| 5 | Select **View Details** on the edited trip. | The details page displays the updated trip values. |

### TC-FUN-006 - Cancel trip editing

| Step | Action | Expected result |
|---|---|---|
| 1 | On **My Trips**, record a sample trip's values and select **Edit**. | The **Edit Trip** form is displayed with the recorded values. |
| 2 | Change one or more fields and select **Cancel**. | The form closes and the trip list is displayed. |
| 3 | Review the original trip card. | The original values remain unchanged. |

### TC-FUN-007 - Delete a trip

| Step | Action | Expected result |
|---|---|---|
| 1 | On **My Trips**, select **Delete** on a sample trip card. | A **Delete Trip** confirmation dialog is displayed. |
| 2 | Select **Cancel** in the dialog. | The dialog closes and the trip card remains visible. |
| 3 | Select **Delete** on the same trip card again. | The **Delete Trip** confirmation dialog is displayed again. |
| 4 | Confirm using **Delete**. | The dialog closes and the trip card is removed from the list. |

### TC-FUN-008 - Add an itinerary day

| Step | Action | Expected result |
|---|---|---|
| 1 | Open **Vietnam Adventure** using **View Details**. | The trip details page and its itinerary days are displayed. |
| 2 | Select **Add Day**. | The **Add Day** dialog is displayed with a required date field and an optional title field. |
| 3 | Enter a date and, optionally, a title. Select **Add Day**. | The dialog closes and the new day appears in the itinerary with the entered date and title, if provided. |
| 4 | Review the new day card. | The card exposes actions to edit the day, delete the day, and add an activity. |

### TC-FUN-009 - Edit an itinerary day

| Step | Action | Expected result |
|---|---|---|
| 1 | On a trip details page, select **Edit day** on a day card. | The **Edit Day** dialog opens with the selected day's current values. |
| 2 | Change the date and/or title. | The changed values are visible in the dialog fields. |
| 3 | Select **Save Changes**. | The dialog closes and the day card displays the updated values. |

### TC-FUN-010 - Delete an itinerary day

| Step | Action | Expected result |
|---|---|---|
| 1 | On a trip details page, select **Delete day** on a day card. | A **Delete Day** confirmation dialog is displayed and indicates that its activities will also be deleted. |
| 2 | Select **Cancel**. | The dialog closes and the day card remains visible. |
| 3 | Select **Delete day** on the same card again and confirm with **Delete Day**. | The dialog closes and the day card, including its activities, is removed from the itinerary. |

### TC-FUN-011 - Add an activity to a day

| Step | Action | Expected result |
|---|---|---|
| 1 | On a trip details page, select **Add Activity** within a day card. | The **Add Activity** dialog is displayed with a required activity name and optional location and description fields. |
| 2 | Enter an activity name and, optionally, a location and description. Select **Add Activity**. | The dialog closes and the activity appears under the selected day. |
| 3 | Review the activity card. | It displays the entered activity name and any optional values provided. |

### TC-FUN-012 - Require an activity name

| Step | Action | Expected result |
|---|---|---|
| 1 | Open **Add Activity** for a day. | The **Add Activity** dialog is displayed. |
| 2 | Leave the activity name empty and select **Add Activity**. | The browser prevents submission; the dialog remains visible and the activity name field is invalid. |
| 3 | Select **Cancel**. | The dialog closes and no blank activity is added to the day. |

### TC-FUN-013 - Edit an activity

| Step | Action | Expected result |
|---|---|---|
| 1 | On a trip details page, select **Edit activity** on an activity card. | The **Edit Activity** dialog opens with the selected activity's current values. |
| 2 | Change the name and/or optional location or description. | The changed values are visible in their corresponding fields. |
| 3 | Select **Save Changes**. | The dialog closes and the activity card displays the updated values. |

### TC-FUN-014 - Delete an activity

| Step | Action | Expected result |
|---|---|---|
| 1 | On a trip details page, select **Delete activity** on an activity card. | A **Delete Activity** confirmation dialog is displayed. |
| 2 | Select **Cancel**. | The dialog closes and the activity card remains visible. |
| 3 | Select **Delete activity** on the same card again and confirm with **Delete**. | The dialog closes and the activity card is removed from its day. |

### TC-FUN-015 - Reset trips to sample data

| Step | Action | Expected result |
|---|---|---|
| 1 | Create a uniquely named trip using the UI. | The new trip card appears in **My Trips**. |
| 2 | Select **Reset Data**. | A **Reset All Data** confirmation dialog explains that trips will be deleted and sample data restored. |
| 3 | Select **Cancel**. | The dialog closes and the uniquely named trip remains visible. |
| 4 | Select **Reset Data** again and confirm with **Reset Data**. | The dialog closes and the sample trips are displayed. |
| 5 | Review the trip list. | The uniquely named trip is no longer displayed and the default sample trips, including **Vietnam Adventure**, are visible. |
