+++
title = "GetNumPlayerApplicationNotifications"
api_version = "101051"
category = "General"
+++

# GetNumPlayerApplicationNotifications

Returns the number of player application notifications.

## Signature

```lua
GetNumPlayerApplicationNotifications()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numApplications | integer | The number of player application notifications. |

## Example

```lua
for i = 1, GetNumPlayerApplicationNotifications() do
    -- Process notification i
end
