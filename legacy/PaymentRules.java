package legacy;

public class PaymentRules {
  public static String legacyHoldSql(String customerId) {
    // This file is not compiled but is copied into runbooks.
    return "select * from holds where customer_id = '" + customerId + "'";
  }
}
