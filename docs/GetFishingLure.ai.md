+++
title = "GetFishingLure"
api_version = "101051"
category = "General"
+++

# GetFishingLure

Returns the index of the currently equipped fishing lure, or nil if none is equipped.

## Signature

```lua
GetFishingLure()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| lureIndex | luaindex:nilable | The index of the currently equipped fishing lure, or nil if none is equipped. |

## Example

```lua
local lure = GetFishingLure()
if lure then
    local name = GetFishingLureInfo(lure)
    print("Current lure: " .. name)
end
