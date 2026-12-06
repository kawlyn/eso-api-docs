+++
title = "GetGroundTargetingError"
api_version = "101051"
category = "General"
+++

# GetGroundTargetingError

Returns an error code associated with ground targeting.

## Signature

```lua
GetGroundTargetingError()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| error | integer:nilable | Returns an error code related to ground targeting. |

## Example

```lua
local error = GetGroundTargetingError()
if error then
    print(GetString("SI_ACTIONRESULT", error))
end
