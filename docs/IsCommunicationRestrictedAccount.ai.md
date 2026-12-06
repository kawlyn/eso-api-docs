+++
title = "IsCommunicationRestrictedAccount"
api_version = "101051"
category = "General"
+++

# IsCommunicationRestrictedAccount

Determines whether the current account is restricted from communication features.

## Signature

```lua
* IsCommunicationRestrictedAccount()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCommunicationRestrictedAccount | bool | True if the account is restricted, False otherwise. |

## Example

```lua
local isRestricted = IsCommunicationRestrictedAccount()
if isRestricted then
    -- Handle restricted account logic
end
