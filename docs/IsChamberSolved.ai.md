+++
title = "IsChamberSolved"
api_version = "101051"
category = "General"
+++

# IsChamberSolved

Checks whether a specific lockpicking chamber has been successfully solved.

## Signature

```lua
IsChamberSolved(*luaindex* _chamberIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chamberIndex | luaindex | The index of the chamber to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| succesfullyStarted | bool | True if the chamber is solved, false otherwise. |

## Example

```lua
if IsChamberSolved(chamberIndex) then
    -- Chamber is solved
end
