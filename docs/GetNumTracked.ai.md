+++
title = "GetNumTracked"
api_version = "101051"
category = "General"
+++

# GetNumTracked

Returns the number of currently tracked items.

## Signature

```lua
GetNumTracked()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTracked | integer | The number of currently tracked items. |

## Example

```lua
local numTrackedQuests = GetNumTracked()
if numTrackedQuests > 0 then
    print("There are " .. numTrackedQuests .. " tracked items.")
end
