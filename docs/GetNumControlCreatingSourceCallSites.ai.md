+++
title = "GetNumControlCreatingSourceCallSites"
api_version = "101051"
category = "General"
+++

# GetNumControlCreatingSourceCallSites

Returns the number of call sites associated with a specific control creation source name.

## Signature

```lua
GetNumControlCreatingSourceCallSites(*string* _sourceName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sourceName | string | The name of the control creation source. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCallSites | integer | The number of call sites for the specified source. |

## Example

```lua
local sourceName = "MyControl"
for j = 1, GetNumControlCreatingSourceCallSites(sourceName) do
    local creationStack, count = GetControlCreatingSourceCallSiteInfo(sourceName, j)
end
