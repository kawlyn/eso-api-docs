+++
title = "GetEnlightenedPool"
api_version = "101051"
category = "General"
+++

# GetEnlightenedPool

Returns the amount of experience points currently in the enlightened pool.

## Signature

```lua
GetEnlightenedPool()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| poolAmount | integer | The amount of experience points in the enlightened pool. |

## Example

```lua
if GetEnlightenedPool() > 0 then
    -- Logic for when the enlightened pool has points
end
