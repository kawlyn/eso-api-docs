+++
title = "GetNumControlCreatingSources"
api_version = "101051"
category = "General"
+++

# GetNumControlCreatingSources

Returns the number of control creation sources currently tracked by the profiler.

## Signature

```lua
GetNumControlCreatingSources()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numFiles | integer | The number of control creation sources. |

## Example

```lua
local total = 0
for i = 1, GetNumControlCreatingSources() do
    -- Logic to process each source
end
