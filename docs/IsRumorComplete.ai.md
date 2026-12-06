+++
title = "IsRumorComplete"
api_version = "101051"
category = "General"
+++

# IsRumorComplete

Checks if a rumor with the specified ID is complete.

## Signature

```lua
IsRumorComplete(*integer* _rumorId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorId | integer | The ID of the rumor to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isComplete | bool | True if the rumor is complete, false otherwise. |

## Example

```lua
local isComplete = IsRumorComplete(rumorId)
if isComplete then
    print("Rumor is complete")
end
