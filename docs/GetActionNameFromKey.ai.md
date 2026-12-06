+++
title = "GetActionNameFromKey"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionNameFromKey

Retrieves the name of the action bound to a specific layer and key code.

## Signature

```lua
GetActionNameFromKey(string layerName, [KeyCode|#KeyCode] keyCode)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerName | string | The layer name to check. |
| keyCode | [KeyCode\|#KeyCode] | The key code to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionName | string | The name of the action bound to the key, or nil/empty string if none. |

## Example

```lua
local actionName = GetActionNameFromKey(generalLayer, key)
if actionName and actionName ~= "" then
    -- Handle action
end
