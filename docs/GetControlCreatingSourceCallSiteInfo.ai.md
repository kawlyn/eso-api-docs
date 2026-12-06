+++
title = "GetControlCreatingSourceCallSiteInfo"
api_version = "101051"
category = "General"
+++

# GetControlCreatingSourceCallSiteInfo

Returns the creation stack string and the count of controls created by a specific call site within a control creation source.

## Signature

```lua
GetControlCreatingSourceCallSiteInfo(string sourceName, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sourceName | string | The name of the control creation source. |
| index | luaindex | The index of the specific call site within the source. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| creationStack | string | The call stack string for the control creation. |
| count | integer | The number of controls created by this call site. |

## Example

```lua
local sourceName = "MyControl"
for j = 1, GetNumControlCreatingSourceCallSites(sourceName) do
    local creationStack, count = GetControlCreatingSourceCallSiteInfo(sourceName, j)
    print("Call site " .. j .. " created " .. count .. " controls.")
end
