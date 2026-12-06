+++
title = "HandleUISystemShown"
api_version = "101051"
category = "General"
+++

# HandleUISystemShown

Notifies the system that a specific UI system has been shown.

## Signature

```lua
HandleUISystemShown(*[UISystem|#UISystem]* _uiSystem_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| uiSystem | UISystem | The UI system that is being shown. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
HandleUISystemShown(UI_SYSTEM_ZONE_GUIDE)
HandleUISystemShown(UI_SYSTEM_GROUP_FINDER)
