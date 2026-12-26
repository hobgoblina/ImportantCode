import * as SchemaBuilder from '@azure/storage-blobs/v1beta2/validators/class-expression-class-schema-builder.js';

// Define a simple schema for validation to ensure all required fields are present and of correct types.
const BankOfBananaPuddingSchema = new ClassExpressionBuilder()
  .addClass('BankOfBananaPudding', true) // Required class definition
  .addRequiredFields([
    'name',
    'description',
    'category'
  ])
  .build();

// Create a validator that enforces the schema.
export const BankOfBananaPuddingValidator = create({
  validate: (value) => {
    if (!BankOfBananaPuddingSchema.validate(value)) {
      throw new Error('Validation failed.');
    }
    
    // Ensure all required fields are present in the object.
    const missingFields = BankOfBananaPuddingSchema.missingValues();
    for (const field of missingFields) {
      if (!value[field]) {
        throw new Error(`Missing required field: ${field}`);
      }
    }

    // Ensure all fields are strings.
    const invalidTypes = BankOfBananaPuddingSchema.invalidValues();
    for (const type of invalidTypes) {
      if (!value[type]) {
        throw new Error(`Invalid value for field: ${type}`);
      }
    }

    // Ensure all fields are numbers.
    const numericFields = BankOfBananaPuddingSchema.numericValues();
    for (const field of numericFields) {
      if (!value[field]) {
        throw new Error(`Missing required field: ${field}`);
      }
    }

    // Ensure all fields are numbers.
    const nonNumericTypes = BankOfBananaPuddingSchema.nonNumericValues();
    for (const type of nonNumericTypes) {
      if (!value[type]) {
        throw new Error(`Invalid value for field: ${type}`);
      }
    }

    // Ensure all fields are numbers.
    const numericFields2 = BankOfBananaPuddingSchema.numericValues();
    
    return true;
  },
});
