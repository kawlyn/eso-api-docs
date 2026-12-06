+++
title = "GetRumorIdAtIndex"
api_version = "101051"
category = "General"
+++

# GetRumorIdAtIndex

Returns the ID of the rumor at the specified index.

## Signature

```lua
GetRumorIdAtIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the rumor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorId | integer | The ID of the rumor at the specified index. |

## Example

```lua
local numRumors = GetNumRumors()
for rumorIndex = 1, numRumors do
    local rumorId = GetRumorIdAtIndex(rumorIndex)
    print(rumorId)
end
